# 40 — Weekly news show «النشرة الأسبوعية» (Aly 2026-11-29)

Working name (Aly picks the final one). One episode a week about the last week's news in: graphics, art (all kinds),
video + film, the industry, AI + models (Higgsfield, HeyGen, ElevenLabs, Kling, Veo, ...), computer science, tech, digital,
products, YouTubers. Made with his AI presenter (twin + voice, `docs/37`, `brand/avatar-studio/kit.json`).
Aly only says «عايز الحلقة» every week; Claude does the rest.

Visual STYLE: not decided yet — Aly will give it. Until then nothing is rendered.

## What Aly asked for (fixed)
- No news told twice. An UPDATE of an old story = say the new part only + point back:
  «زي ما قلنا في حلقة <N> (<date>)» + that episode's thumbnail + date + QR to the exact minute (youtu.be/ID?t=sec).
- A short, nice INTRO that tells new viewers what the show is.
- Between every two news items: a smart TRANSITION, picture AND sound (one sting, the same every week = show identity).
- Fast, light tone, some jokes (افيهات) — jokes never on the facts, and never a joke that makes a fact wrong.
- Sources on screen for every item, and at the end: «المصادر كلها في الوصف». Description lists every source per item.
- Platforms: YouTube 16:9 full episode. IG / TikTok / FB: see «Platforms» below (Claude's opinion, waiting for Aly).

## Sourcing (project rules, CLAUDE.md of Content Creator)
- Every item needs at least ONE primary source (the company's own blog / changelog / release notes / official account /
  paper), checked with `tools/evidence.py` (quote verbatim + marked screenshot). News sites = second source.
- Rumours / leaks / one tweet only -> «لسه إشاعة» label, or drop. Weak only source -> «معلومة ضعيفة المصدر».
- Sources disagree -> say they disagree.
- Wikipedia = never a source.
- Modern politics: avoid; only dates + facts if a tech story touches it (rule of 30 June 2013 applies).

## The news database (`tools/news/news_db.py`)
SQLite `projects/النشرة الأسبوعية/news.db` (+ text backup `data/weekly-news/news.json`, in git, written on every publish
and by `backup`). NEVER move the show root folder off the PC (episode folders may move, the db must stay).
- `stories` = one topic thread across weeks; `items` = one news item in one week (new / update);
  `sources` = url, publisher, date, exact quote, marked screenshot, checked.
- Matching: same source url (normalised) or near-identical title = DUPLICATE (skipped). Title + shared names = SAME STORY
  -> stored as UPDATE pointing at the last aired item of that thread. A shared company name alone is not a story:
  such a match is flagged `needs_review`; fix with `link <id> --new` or `--story ID --changed "..."`.
- An update without `what_changed` is not news: say exactly what changed, or drop it.

## Weekly pipeline (Claude, after Aly says «عايز الحلقة»)
1. `new-episode.bat` in the show folder (or the same by hand) -> `projects/النشرة الأسبوعية/<date> epNN/`.
   Week window = day after the last episode's `week_to` -> yesterday (nothing missed, nothing twice).
2. Research: WebSearch over the week window, every field in the list above; official sources first.
   Write `research/candidates.json` (format in the tool's docstring), 15-30 candidates.
3. `news_db.py add research/candidates.json` -> NEW / UPDATE / DUPLICATE report; fix flagged matches.
4. Pick ~8-12 items (importance + variety + what Aly's audience cares about). Show Aly the list ONLY if he asked to choose;
   otherwise go on. `pick N <ids in order>` — order: strongest first (hook), mix fields, lighter item last.
5. Evidence: `tools/evidence.py` for every picked item (quote + marked screenshot) -> set `checked`.
   `export N` must print no WARNING.
6. Script (skill `aly-reach-method` + `aly-content-assistant`): hook = the biggest news of the week in one sentence,
   intro (~8 s, who we are + what the show is, shorter for returning viewers), items (each ~30-60 s: what happened, why it
   matters for a designer / video maker / developer, one joke max), callbacks for updates, ending = sources in the
   description + subscribe + «نتقابل الجمعة الجاية».
7. Voice + twin (HeyGen, credits — say the cost first, shortest test first), motion in the style Aly gives, render.
8. Deliver: `output/epNN.mp4` + `epNN.txt` (العناوين: / الوصف with chapters + `news_db.py sources N` + one #hashtag line /
   الكومنت المثبت:) + vertical cuts (see Platforms).
9. After Aly uploads: `publish N --url https://youtu.be/ID --thumb <thumb> --starts starts.json` (item -> start second
   = the chapter times), so later callbacks get the right minute. Then commit the backup json.

## Platforms (Claude's opinion 2026-11-29, Aly to confirm)
- YouTube: the full episode 16:9 (as he asked) + chapters per item.
- Facebook: the full episode 16:9 too (FB plays long horizontal videos well) + the vertical cuts as Reels.
- Instagram + TikTok: NOT the full horizontal episode (horizontal = small video with black bars on a phone, reach is low,
  IG Reels max length also limits it). Instead: each strong item = its own vertical 9:16 reel (native relayout, his rule
  `aly-vertical-native`: never a 16:9 frame inside 9:16), 30-60 s, end card = episode thumbnail + QR.
  Optional: one weekly «أهم 3 أخبار» vertical recap (~60-90 s) linking the full episode.
- YouTube Shorts = the same vertical cuts.
