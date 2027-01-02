# 46 — A script series: many episodes written word for word in Aly's voice

Learned on «كومبيوتر من الصفر» (Ramadan 2027, 30 scripts, 72 notes from Aly = 480 small items, three full reviews, December 2026).
Use it for ANY explainer script or series, also for one episode. The series itself (scripts, sources, simulator files) = its `knowledge/README.md`.
**Starter kit (tested in an empty folder):** `tools/recipes/ramadanComputer/scripts/` = the same tools + one small example episode.
```
cp -r tools/recipes/ramadanComputer/scripts/. "projects/<date> youtube <name>/knowledge/"
```
While the Ramadan project is on the PC its `knowledge/record/` is the newest version of the tools.

## 1. Order of the work
1. **The goal before the examples.** What does the viewer leave with, besides the information? (Ramadan: fun first, finds out late that they learned to think.) Examples may change, the goal may not.
2. **The map:** every episode in one line: what we have ← what we win ← what the next one needs. Every question is opened in one episode and closed in another (the notebook «أسئلة لبعدين»).
3. **ONE trial script,** then his verdict, then the rest IN ORDER. Never write episode 9 before 8 is finished.
4. **Build and run** every circuit, program or machine BEFORE its script is called final (7 of the 30 scripts changed because of it).
5. Review (section 7) → he reads → numbered notes (section 6) → «نفذ» → he records ONE episode completely → then the rest.
- He works from **small PDFs** (one episode = one file). A big guide = our reference only: «ضخم و معقد… انا كدا مش هقدر».

## 2. One episode
Order of every idea: **see it ← ask ← guess ← try it ← understand ← name it (only if the name helps) ← use it ← new question.** Live the question first; the answer comes after it.
- First line = something happening, never «النهارده هنتكلم عن». Last lines = a question that pulls to the next episode + a closing that motivates («حلوة القفلة الختامية اللي فيها تحفيذ دي»: his favourite sums up HOW we thought, not what we said).
- **«هو إيه أصلا؟»** = what the thing really is, 2–3 lines + a source or a video, then straight back to the story. A step the episode is built on gets its own section instead.
- Reel = the strongest moment, cut from lines already recorded, never a summary. Exception: the episode kept only a short version of that moment → film the reel alone (`REEL_OWN` in `epNN.py`).
- Voice: `aly-content-assistant` → `references/voice-and-style.md`. About **130 words a minute** of talk; pictures and silences come on top. No Fusha, no lecture, no personal story, no old video, nobody told that a «skill» is being taught.
- **Length is not a measure** («لو الحلقة دخلت في ساعة حتى»): best explanation, no padding, no harmful shortening.

Data (`record/epNN.py`): `CTX` 3 lines · `NEED` tools · `TRY` = (experiment, steps, [(youtube id, what to watch)], warning) · `S` = [(section, [(he says, on the screen[, drawing])])] · `[E12]` in the screen column = the source small on screen · `REEL` · `SRC`.

## 3. Ten questions before he sees anything (from HIS way of criticising)
1. What made people think of this, and who needed it? 2. Why does it happen? 3. A simple, cool proof with things from home, on camera, BEFORE building on it («اهم حاجة في الحاجات الاولية دي مثال يثبت» «تجربة روشة» «و بسيطة»)?
4. Do we use anything not explained yet? 5. Does it contradict something said before? 6. Is this the simplest wording? 7. Word and unit defined before use, with their origin, in Arabic too? The unit before the number.
8. How do we know it, who discovered it? 9. Source and its exact sentence? 10. Does the closing pull and motivate?
- He says «مفهمتش»? The explanation is wrong, not him: new wording or a new example, never the same words again. He asks «ليه؟» about a detail? There is usually a real hole: check the physics first, then answer.
- Names and dates only when they answer «who needed it, how do we know»: one or two sentences, never a history lesson. Never «the first …» without a source that says exactly that; disputed = say it is disputed or leave it out.
- Every tool is deduced step by step (we want X → so this part must do Y → so we use Z), and it appears after the need for it.
- Example order for numbers and languages: Arabic, Pharaonic, English, Latin, Chinese; only the ones that serve the point.
- From his 22 notes on episode 1 (2026-12-26): something already clear gets one line, not a section. A real need comes before every operation (5 guests, 3 dates each → multiplication). The easy example by hand comes BEFORE the historic one (a 7 through a holed sheet, then the loom). A machine that needs hours is not opened: say so honestly and show which step of the ladder leads to it. His proud numbers first (what it could do), then why it was never built, then what was built instead.
- Safe for kids: no rude joke, gesture (binary 4 on the fingers) or betting word, cards instead of dice.

## 4. Drawings (27 of 47 jumps found in the last review were in the DRAWINGS, not in the speech)
- The line asks → the drawing asks too. The line watches → the drawing shows only what is seen. Cause and result land with their own line.
- No name, sign, unit or letter on screen before it is said. An empty drawer is drawn empty.
- Same example, same number of things as in the line and in the experiment. Arrows go the way it really happens. Curves are computed, not sketched. «+» and «=» only for real sums; otherwise «و» and «←».
- Look at them BIG (`review/bigsheet.py`): small pages hide mistakes.

## 5. Facts and sources
- Every fact: link + the exact sentence + a screenshot with the sentence highlighted (`research/shoot.py`; one line per source). **Look at every picture**: cookie boxes hid the sentence in 29 of them. The sentence must say THIS, not something near it (`review/claims.py`).
- Every number that is spoken is computed again by a script. Wikipedia is a way to the source, not a source.
- Experiment videos: watched to the minute, with what to look at. No video found → the steps in full detail.

## 6. His notes: numbered, in a file, nothing lost
He talks, I write it down at once, before answering: «اي تعديل بقوله متسيبوش في الشات بس… و رقمهم علشان مفيش حاجة تتنسي». **Nothing is executed before «نفذ».**
```
python record/edits.py add "5 (المكان)" "كلامه بالحرف" "هيتعمل إيه" "6: هيتعمل إيه في الحلقة 6"     # next number by itself; rule for all = "عام (الـ 30)"
python record/edits.py how 51 "- «الجملة الجديدة.» ⟦اللي على الشاشة⟧"      # wording · src = a source · vid = a video
python record/edits.py new                                                 # his small PDF with only the new notes
python record/edits.py go 51        # he said «نفذ»  →  edit, build, LOOK at the page  →  python record/edits.py done 51.1 "الحلقة 5 ص 4"
python record/edits.py open         # must be empty before I say it is finished (only what HE does by hand may stay)
```
A change in one episode has echoes: `python record/read_eps.py find <words>` before and after. Leftovers hide in 3 places: a bare number («في 12»), words inside a drawing, and a far episode that goes back to the old example.

## 7. A deep review («راجع كله تاني بعمق»)
The computer's checks are NOT a review. A review = every line read twice (once hunting mistakes, once as a viewer who knows nothing), every drawing seen big, then the episodes compared with each other (openings, closing questions, notebook, promises kept, repeated phrases). Never say «اتراجعت» for an episode that was not read line by line.
| Question | Command (from `knowledge/`) |
| --- | --- |
| Does the source say exactly this? | `python record/review/claims.py 7 8` |
| Drawings big, beside their lines | `python record/review/bigsheet.py <folder> 7 8` |
| Drawing ahead of the speech? | `record/draw_first.py` · `review/qdraw.py` · `review/labels.py 7` · `review/ar_first.py` |
| Words on words, cut words | `record/draw_clip.py 7` · `record/check_all.py` |
| Every agreed sentence is in the script, letter for letter | compare the «…» lines of the notes with `S` before marking anything done |
| Is every English word named on its first use? | `record/first_words.py` |
| Code or equations flipped by the Arabic text? | `review/paren.py` (silent = fine) · `review/eqs.py`; cure = backticks |
| All «هو إيه أصلا؟» in a row | `review/mahia.py` |
| Recording guide still matches the script? | `review/guide_vs.py` |
| Which PDF page is this line on (for ✓)? | `review/page_of.py 13 "words of the line"` |
| Is the sentence really on that web page? | `review/peek.py jobs.txt` |
| Reel lines, episode numbers, file names | `record/read_eps.py check` |

## 8. My mistakes on this series (never again)
- Said «reviewed» after automatic checks only; he asked «راجعت باقي الحلقات كلها ؟».
- Kept a note only in the chat. Shortened an explanation to keep the episode short.
- Built the next step on something never proven on camera; used 5 Volt before saying what a Volt is.
- Changed the numbering and left old numbers in texts, drawings and guides.
- Wrote a wrong count from memory in the README: count with a script, every time.

## 9. What the 54 notes of 2026-12-29 taught (gaps found by comparing a recorded episode, his videos and a physics book)
- **Prove before naming.** Nobody says «Electrons» before the experiments that force them on us: bits or liquid (closed boxes on a scale) → negative (the ray in the tube) → the same bit in every metal → loose in the wire (glitter goes on turning when the cup stops) → the name. Until then the drawing uses neutral yellow dots (`nos()` in `draw.py`).
- **One fixed question can close a whole family of gaps.** «مين التاني؟» in every charging experiment answered why the same two tapes push once and pull once.
- **Say no to the wrong idea in the viewer's head at the second it appears** («أكيد حد قال في سره: ده مغناطيس»), with a table of what he just saw, not four episodes later.
- **Maths: no maths episode.** Every idea is explained where it is first needed, together with everything under it (1.5 on a ruler → a cut date → milli → 5 ÷ 1000). Keep one map of ideas, prerequisites and episodes. An episode that needs six new ideas is two episodes.
- **Big numbers:** the sum is written on screen for 3 seconds. A number nobody can feel is turned into time (19 milliard = 600 years of counting).
- **A lab number belongs to the episode's own machine:** the «equal start» test was run again on the network of that episode and gave 18 against 94, not the 32 against 98 of another network.
- **Honest limits stay in the text:** a car lands beside the cat on two questions, so two questions are not enough. The hole in the example became the next step of the explanation.
- Reviewing question number 11: which contradiction can stop the viewer here, and do we answer it?
- **Renumbering order:** back up → move the files → every «الحلقة N», «بعد N حلقات», «آخر N حلقات», simulator file names, guide, map, notebook links → then the content. Each distance («بعد 8 حلقات») is counted again by hand.
- **Editing many episodes at once:** `ed.py` (a key must match exactly one line, reports lost reel lines and sources without evidence), `adddraw.py` + `see.py` (new drawing seen big before it enters a page). Marking done: a list «item → words of the line that does it», the page is looked up in the built PDF, and a missing line stops everything.
- A drawing under a line that ends in «...» must not show the answer: give it a «؟» version.

## 10. What note 127 (2026-12-29) taught: «we use it, but do we understand what it IS?»
- **Knowledge lives apart from the script.** `knowledge/10_المعرفة/` = `body.md` (written) + a sources table built from `evidence.json` (`build.py`; copy in `tools/recipes/ramadanComputer/scripts/knowledge_build.py`): certain / open today, history by years, who moves where, sentences we never say, ideas left out and why, which book or video was read fully or partly.
- **The skeleton of any «how do we know» story:** effect → rough explanation that already works → contradiction → deeper explanation → we can do more → what is still open. Show it first with an object on the table (a sealed box that is shaken, turned, tried with a magnet, never opened), then with the history.
- **3 questions, never one:** does it exist, what are its qualities, what is it (ماهية). «I do not know what it is» never means «there is nothing».
- **A word used without being explained is a gap.** `grep` every term for its first use (he caught energy, the arrow from + to −, the place of the resistor). Explain it where it is first needed, with something on the table (energy = a bottle on a thread let go at the nose).
- **Depth is in everything:** start from what the viewer thinks he understands (a gear, his own eye), then the hard topic.
- **Living scientists:** say the year and the person; two serious people who disagree are better than «science says».
- **Faith in a science script:** short, sourced, announced as his own word («ده مني أنا، مش من الفيزيا»), never «science cannot explain it, so God», never open a doubt a child has not heard. Someone qualified reads it before recording.
- **Second reader:** give the final text to Codex with: wrong statements, jumps, repeats, what to cut. Take the corrections, keep Aly's own requests, tell him what the reader would cut.
- **Every changed line with its page** for his review: `record/changed.py <backup> 2 3 8` (copy in the starter kit), then one PDF: summary, hand tests, all lines.
- **Page counts are a check:** the one-page guide and the map grew by a page after the edits; compare with the backup before sending.

## 11. The book rounds of note 127 (2026-12-29): how a strong source enters a script
- **Read page by page with the script open beside it.** A keyword search missed the best passages. One notes file per author (`research/reading_science/<author>.md`): exact words, chapter or page, the episode it serves.
- **The author's own words only**, never a quote inside a quote. Before the quote: the real situation it was said in and the question it answers; after it: what it means for us. A «القائل» line under it (`{القائل: …}` at the end of the picture text).
- **4 questions before a fact enters:** who else says it, independent and modern? How deep is this source (for everyone / needs focus / textbook / original paper)? How far do we trust it? Is it still true this year? What nobody else says is called an attempt or an opinion on screen too.
- **A voice from the viewer's own country.** One great scientist who wrote for people (Dr. Ali Moustafa Mosharafa) carries the idea better than ten foreign names. Read ALL his books, then check his old numbers against today (age of the Earth, mass and speed, the ether).
- **Old and modern together:** the old book gives the beautiful sentence, a university text of this year gives the exact wording. Say the exact one, show both.
- **Currency check before delivery:** list every line with a year, a record, «لسه», «أكبر», «محدش». AI, mathematics and measurement lines went out of date within weeks. A fresh news line gets a note «check again before recording».
- **When the news is about the tool or company that helps us (Claude), say so to Aly** and take the confirmation from outside magazines only.
- **Archives are gold:** referee reports (Royal Society «Making Science»), handwriting, first letters. Free licence → the sheet itself on screen with the credit.
- **Open a hard topic with a game the viewer plays on himself** (rate yourself 1–7, explain out loud, rate again), before any definition.
- **Look for the place where the question turns round** (we ask what electricity is made of; it turns out the table itself is held together by it). It is usually missing and it is the strongest line.
- **A site that shows a human check is never bypassed.** Read it in the visible browser, or photograph the text already saved as a local page that carries its link and date, and tell Aly that this is what the picture is.
- **Look at every source picture:** pages whose pictures load late push the sentence out of the frame (`shoot.py` loads them first now).
- **One map for him:** `tools/recipes/ramadanComputer/scripts/books_map.py` = claims (first source, who else, who disagrees, how sure) + books (about, depth, trust, how much we read) + newer editions of what he already owns.
- **Mark experiments by risk, sparingly** (Aly: «اي حاجة ليها فيديو او مليون المية هتشتغل لو جربتها متعملهاش احمر»): red only when the result is not sure AND nobody filmed this same experiment; green = proven in the card's video; yellow = sure. Red shows inside the script line (what can happen, what to do then) and in one list PDF: `risk.py`, `risk_list.py`. My first pass marked 53, he kept 15.
- **Say the length in his own speed** (ep 1: 79 words a minute) and give the order in which lines can be dropped while recording.

## 12. What notes 128–159 (2027-01-01) taught: the order of the STORY
His words: «انت خليتنا بنعمل تجارب على حاجات مصنوعة بالفعل فا بقيت القصة بالشقلوب احنا محتاجين نفهم فا نخترع الاجهزة».
- **Nothing ready-made enters before its problem.** For every device write: which problem, which idea solves it, then it appears, then its name. Test per episode: a two-column table «problem | invention»; an empty left cell = upside down. (Battery = two metals fighting over Electrons and our wire as the only road; meter = a balance; lamp = a wire that glows, air taken away; resistor = a piece of pencil lead in a cover.)
- **If it must come early, say it is borrowed** («سلف»), write the episode where it is opened in the notebook, and keep the promise there.
- **Understanding before the machine, also between episodes:** the episode about what things are made of comes before the battery. When he asks «do we need one more episode?», first look for the content we already have in the wrong place. Swapping two episodes kept the count at 30.
- **A comparison is not a proof.** Before a ladder, a tap or a tug of war: how did they find it, who, which year, which experiment. The comparison comes after.
- **Contradictions between neighbours:** list for each key word what every episode says about it (who moves? more charge = more push?). «More = stronger» is only true on the same thing: push is crowding, not a number (Faraday 1833, §363–366, 8 and 15 jars).
- **When the experiments cannot decide, say it on camera** («يا ده خرج يا عكسه دخل، النتيجة واحدة») and use the gap as the hook of the next episode. Never let a drawing decide it silently.
- **Start from the viewer's own life** (a shock from a friend's hand, a birthday balloon), then awe, then «magic or magnet?», then questions asked to the thing one by one, each with its year on one growing time line.
- **History is often the best order.** His own free outline followed 1600 → 1729 → 1733 → 1746 → 1752 without knowing it. Check the real order before inventing one.
- **Certain / still a guess:** two cards at the end of a discovery episode.
- **Real debates make depth honest** (Mach and Boltzmann, Einstein and Bohr, Koch and Chalmers): names, year, source, and that they stayed friends. A bet is told as «اتفقوا» and «الهدية» (children).
- **An experiment he will not do by hand** needs a video, and the lines are written in the order of that video. Silent videos: `tools/stream_sheet.py` shows 8 small frames without a download.
- **When he thinks out loud and asks for an opinion:** answer first with a table «good / needs work / what I did», and the same honesty about our own text.
- **Big rewrite:** `gen128.py` in the starter kit builds a new episode from the archived one: `K(ep, "start")` keeps a line he liked word for word, `N(...)` is new. `say2.py 9 10 11` prints only what he says, for reading many episodes with one new rule in mind.

## 13. What notes 162–167 (2027-01-01, night) taught: how things work first, what they are made of when we need it
His words: «انا اكتشفت ان الذرة اكتشفت بعد ما هما عرفوا الكهربا و عملو ادوات», then «راجع بقى كل السكريبتات علشان كدا في حاجات واقعة منك و السرد مش مظبوط كفاية كدا».
- **Check the order of DISCOVERY, not the order of the textbook.** Battery 1800, Ohm 1827, generator 1831, lamp 1879, Electron 1897. I had put the atom before the battery («understanding before the machine»): logical, but it made a whole chemistry episode wait for its reason. The deep layer comes at the moment the story cannot go on without it (a switch with no moving part = a material that is the switch). This corrects §12 «the episode about what things are made of comes before the battery».
- **An unknown kept open on purpose is a hook.** «Who walks in the wire?» runs over 4 episodes: one time line whose last place is a question mark, yellow dots without a sign, the arrow called an agreement. Then one episode answers it and goes back to every «لسه» that was said.
- **Hiding a name means the drawings too.** Search words AND pictures (`unk()` strips signs and arrows from an old drawing). One minus sign on a moving dot gives the answer away.
- **Without the deep word, explain only what the eye sees** (zinc dissolves, copper sticks) and say openly what is not known yet.
- **Answer «why do I need all this?» with a number, not a promise.** The program of the last episodes, made of gears: 15 machines, over 100 m, 113 days to read one digit, computed from OUR model and the inventor's own figures (`check_numbers.py`), marked as an estimate. The same picture comes back each time something gets smaller or faster.
- **Familiar against unseen:** a gear is easy because the eye knows wheels and mills. Say it, then the viewer accepts the slow way.
- **The human first:** logic and algorithm belong to people (an umbrella, crossing a street, Aristotle) before the machine; the turn to AI is «what if we do not know our own steps?».
- **Moving episodes:** copy the archived files to the new numbers, edit with `ed.py`, map every «الحلقة N» (speech, cards, needs, guides, map, risk marks, knowledge, maths map), then read all episodes in order with one question per line: which problem brought this in, is the open question closed, is the name early? The full read found 7 gaps that no script check could find (a tower in the last episode still in the old order, a picture pointing at a wrong episode, a function never named).
- **When he sends pictures from another AI:** check each fact against a strong source, take what the story needs, say what stayed out and why.

## 14. Note 168 (2027-01-01, late): no experiment by his own hand, every one is shown from a real video
His words: «اول تشوف بديل من اي تجربة اني معملهاش بنفسي لان حاول تاعمل البلونة و المسطرة و مش نافعين معايا اي حاجة هعرضلها فيديو بدل ما اعملها».
- **Write every new experiment from a video from the first draft:** find the clip, then write the lines in the clip's order and with the clip's numbers. His hands only hold things that cannot fail (a lemon, a closed box).
- **Three replacements, in this order:** a real clip · the computer screen (simulator, Python) · a drawing. No clip and no source = the line leaves. `record/instead.py` holds them with the seconds; its check fails when a card has no replacement.
- **Check a clip twice:** see it from start to end (`tools/yt_board.py`, no download), AND read what is said (auto captions). Of 45 new clips two said something else than their picture: a spark that «did not charge» the jar, a lamp that was only a resistor. Old «green» cards were not safe either: one was a slide, one had dice, one a rude finger sign.
- **His role on camera:** play, stop one second before the result, ask «تتوقعوا إيه؟», go on. And say openly that it failed at his home (a physics teacher says the same in front of her class: too moist).
- **Rights:** short clip, channel name on screen, his own words over it; prefer Creative Commons (rare: 5 of 93). Write the owner's contact when the film gives one.
- **YouTube blocks after about 250 requests an hour** («confirm you're not a bot»): stop, use what is saved. Three at a time, cache everything.

## 15. Notes 168–170 executed (2027-01-02): a whole series moved from his hands to clips, and knowledge taken from videos
His words: «نفذ كل حاجة و خليك ماشي بطريقتي وفلسفتي», and before it «انا قصدي ناخد منهم للسكريبت مش ناخد لقطات».
- **A failure is a better hook than an excuse.** His balloon and ruler did not work. Said openly as a riddle («ليه هما آه، وأنا لأ؟»), then solved by the viewer with a fact the episode teaches anyway (water kills the charge = humid air).
- **Write the lines on what the clip shows, with ITS numbers.** The prediction «5 on 1000 = 5 mA» stayed a real proof only because a clip with exactly 1000 Ohm exists (5.03, then 9.09). Search with the number in the query («1000 ohm aka 1k resistor current measured»). A clip that needs a thing not introduced yet (an LED in ep 3) is wrong even if it is good.
- **A clip can spoil the story:** its speech says a name too early (mute it), or its picture gives away a later surprise (the glowing pencil lead came before «the pencil conducts!»: moved after it, and it became a second surprise).
- **«أنا» leaves only the experiments.** «أدعكها، أوصّل» → «تتدعك، يتوصّل، بصوا»; the thinking («نفكر، نخترع، نغيّر حاجة واحدة») stays his. After it: search the scripts for the first-person verbs and for «إيدك» in the picture column; only gestures may remain.
- **A video he sends = knowledge.** Read all its speech, then three lists: already there / missing / our text says the OPPOSITE. The last one is worth the most: two videos showed that our ep 3 («the charge carries the load») contradicted our own ep 5 («no charge travelled»). Each fact then gets a book or an official page; the video is never the source.
- **New knowledge should close a loop, not add a stop:** the motor's switch «that presses itself» (ep 5) is now the seed of the Relay that remembers (ep 13); the field runs 2 → 5 → 6 → 24.
- **Give a device its problem:** the clock was introduced with a band of musicians; now with the adder that says 6, 4, 0 before 8 (checked gate by gate with a small simulation, and in a book).
- **Same comparison as a fresh local video = change ours,** even if ours was first. Facts stay.
- **After moving episodes, search «الحلقة الجاية» too:** one promise still pointed at the old order.
- **Tools:** `instead.py` (clips, check both ways), `[▶name]` in `build.py`, and an index editor that rewrites one row and keeps its drawing (`tools/recipes/ramadanComputer/scripts/rows_edit.py`).

## 16. Notes 161, 171, 172 (2027-01-02, night): his own PDF again, and what a GPT summary taught
- **He does not read the script aloud.** He looks, understands, remembers, and says it his way. So a line is one idea he can catch in a glance: episode 1 = 21 words on average, nothing above 40. Split long lines at the end of an idea; never delete an idea to get there. Prove it: old and new text joined must be identical.
- **A clip must not change the idea.** The copper wire of his PDF became a thread because the clip had a thread; the note stayed ✓ for a day. After every swap compare with HIS text.
- **Three columns, not two:** what we SAW, what we CONCLUDED (strong evidence, still not seen), what we do not know. We had written that we «saw» the field.
- **Every claim carries its limit:** conductor / insulator is a ladder (20 zeros), Ohm's law is not for everything, two effects look different «are they relatives? not known yet».
- **A mechanism in steps beats a word:** «the air breaks down» became one electron hits, 2, 4, 8.
- **An outside summary (GPT, a friend) is a list of suspicions, not a source:** check each point against our text, then find the original page. It was right on method; the facts came from Gilbert 1600, Du Fay 1733, OpenStax.
- **My own first answer was wrong too** («the bigger push made the thread conduct»). His summary corrected it: say so, fix the note.
- **An old book can hold his failure:** Gilbert wrote in 1600 that damp weather weakens the pull, exactly what broke his test at home.
- **A promise line after the greeting** must name something that really happens in that episode; no betting words.
- **A hook belongs to the STORY of the series (note 173).** «مش عايز hook ملهاش علاقة بقصة السلسلة»: the flying ring was spectacular and said nothing about the computer. Test for every opening: does it raise the question this episode answers on the way to the series' goal? A spectacular experiment stays, inside, where its question is asked.

## 17. Notes 174–178 (2027-01-02, «تعديلات 4»): the script became glance cards
He was upset («انت لخبطتني», «حاسس ان بعدنا عن هدف السلسلة»): every round had added facts, and the page had become something to READ. He films while looking.
- **One step = one card** (`record/card.py`): number, headline (max 10 words), max 4 short lines, one big picture. Page 1 = the ladder of all headlines. Clips and sources at the end. Episode 2 went from 3,636 words to 765, episode 3 from 3,119 to 464, and no step of understanding was lost.
- **A quote** stands alone in a box with the name and year. **History** = one small line with the year, he may skip it.
- **No back references** («فاكر», «خليك فاكر», «من الحلقة 4»): each card stands on the one before it. The story is closed in itself.
- **Not about persons.** «مش فارقلي مين اللي عمل التجربة»: we do the experiment with the viewer; who did it first is a small line.
- **Every card serves one of the three goals, or it goes:** (1) build the computer step by step, (2) no jump: cause and experiment before the name, (3) how do we know: qualities or essence, how sure, what is open. «مش هيتبني عليها اي حاجة» = delete, even when the fact is true and sourced. Keep the deleted knowledge in the knowledge file, not in the script.
- **A device we do not need open stays a closed box.** The battery lost its chemistry: it pushes, it has two ends, it can be swapped for any source.
- **Essence talk waits** until the working knowledge is finished (electricity, atom, Transistor), then comes in one place, as a ladder of stages with the contradictions of each stage.
- **Knowledge piles up by review rounds.** After every round ask: did the page get longer? If yes, what left? A review that only adds is a bad review.
- **Technical:** `7 - 3`, `a = b` inside an Arabic line need `<bdi dir="ltr">` (card.ltr), never on text that already holds links; emoji newer than Emoji 12 print as an empty box; a CSS class name shared by two pages (`.mp`, `.gh`) breaks the second one; look at every page after a change of the shared CSS.
- **Tools:** `to_cards.py` (old rows → cards, keeps head, reel, sources), `clips_keep.py` (drop clips no card shows), `page_sheet.py` (pages side by side).
