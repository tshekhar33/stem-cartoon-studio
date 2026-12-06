# Studio playbook: how we make a long video from the owner's narration

This is the working memory of the production process the owner and Claude have built across the calculus,
hyperbolic functions and three-slopes films (1–4 Nov 2026). **Read it before starting a new video**, follow it,
and update its lessons ledger at the end of every film. The owner asked that this process is never lost.

Related standards still apply: `AGENTS.md`, `LONGFORM_RULES.md` (hook test), `RIGOROUS_STEM_VIDEO_SYSTEM.md`.

## 0. What the owner sends and expects

- **Input:** an ElevenLabs narration MP3 (voice "Liam – Energetic Social Media Creator"), usually with no script
  text; sometimes a reference video from Median (a Vietnamese maths channel) to learn editing from.
- **New route (from 16 Nov 2026):** the owner runs the Studio prompt chain (`CHANNEL_GROWTH_PLAYBOOK.md` section 9)
  and sends the answers and the chosen cover; Claude reviews them, writes `script_source.py`, the storyboard and
  `audio/ELEVENLABS-SCRIPT.md`, and the owner records after the gates pass (`projects/trig_shortcut/` is the
  template). With the script known, section 2's transcript reconstruction is skipped: align straight to the script.
- **The owner's chosen script is used word for word** (rule set 16 Nov 2026, after the signed-area draft was
  rewritten and the owner rejected it). When the owner picks a Studio hook and outline, the voice-over stays exactly as
  chosen. Claude builds it faithfully, fixes only what is off the voice (numbers on screen, units, covers), and lists
  any line it would query, with the smallest fix, for the owner to decide. Never rewrite the chosen script unasked.
- **Expectation:** analyse deeply, plan, build and render a finished film in the house style, and improve on the
  previous film every time. Then a 1080p master, review copies, thumbnails with titles, and an honest QA report.
- **Communication:** the owner often asks for the "caveman" voice in chat (terse). Code, docs and commits stay in
  plain prose. Report failed gates plainly. Never publish or merge; the owner reviews.

## 1. Set up the project

1. `projects/<slug>/` with `audio/`, `tools/`, `research/`, `design/`. Copy the kit from the last film
   (`kit.py`, `film_base.py`, `hk.py` formula engine) and the tools (`build_script.py`, `force_align.py`,
   `align_anchor.py`, `captions_from_timing.py`, `audit_video.py`, `make_audio.py`).
2. Copy the upload to `audio/narration_v1.mp3` (git-ignored) and make `audio/narration_16k.wav`.
3. Measure it: duration, loudness (`ebur128`), true peak.
4. In a fresh container: create `.venv`, `pip install skia-python numpy scipy pillow pocketsphinx`,
   `apt-get install libegl1 libgl1 fonts-ibm-plex lmodern fonts-stix`. Check out the working branch.

## 2. Rebuild the transcript (no script comes with the audio)

1. **Free recognition** phrase by phrase between pauses (pocketsphinx en-us).
2. **Rebuild the content words from the maths** ("co sign" = cosine, "oilers" = Euler's).
3. **Constrained decoding:** a JSGF grammar of alternative wordings per unclear window; the decoder picks one.
   Add missing words to the custom dictionary first, or the grammar fails.
4. **Phoneme decode** (allphone) for the windows the grammar cannot settle.
5. Write `script_source.py` (acts, sentence ids, `[[tag]]word` cues), run `build_script.py`, then
   `align_anchor.py` with `CUSTOM` pronunciations → `timing.forced.json` → copy to `timing.json`.
   Gate: every sentence `forced`, 0 non-monotonic steps.
6. Record method and the words still uncertain in `audio/TRANSCRIPT-NOTES.md`; ask the owner for the script text.

## 3. Check before designing

- `tools/verify_math.py`: every claim and every number on screen (all must pass).
- `hook_lint.py` and `structure_lint.py` (section 10) on `timing.json`. The narration is already recorded, so a
  FAIL is reported, not "fixed" by cutting the owner's words; suggest the re-record line or a v2 edit.
- Reference video (if sent): contact sheets every 2 s, 6 fps strips around key moments, hue-mask presence
  measurements. Keep frames in the scratchpad only; never commit reference frames or transcripts.

## 4. Design

- **One world per film** in which the maths is the set (Dusk Railway, Lantern Lake, Night Fair). House palette:
  navy night, cream ink, yellow highlight, teal, coral, lilac, sky, gold. Latin Modern for maths; Inter/Plex for
  labels. No text under 30 px at 1080p. Keep the bottom 13 % (y > 940) free of key text.
- **Pip is a participant, not a mascot** (`projects/three_slopes/research/STICKMAN-ENGAGEMENT-STUDY.md`):
  35–45 % screen time, always doing a job (stagehand, typesetter, rider, measurer, reactor), one prop that *is*
  the maths, close-ups for character beats, transitions he carries, a cold-open question he carries to the end,
  and an end screen he hosts with the slots clear.
- **Joins:** transforms and dissolves inside one world; a hard cut only for a deliberate jolt.
- **Every visual change lands on its spoken word** (`C(tag)`, `C.word_time(sid, word)`); ask before reveal.
- Write `design/VISUAL-BIBLE.md` and `design/SHOT-LIST.md` (every cue mapped; YouTube chapters).

## 5. Build

- Engine: `mograph` (skia). `film.py` lists SHOTS (name, start, "dissolve"/"cut"), draws each shot's function,
  adds a gentle camera drift, 3-sample motion blur, bloom, grain.
- Pip: rig v3 (`src/mograph/stickrig3.py`): `key`, `walk`, `look`, `grip` (IK hands to a moving target),
  `offset` (riding), `add` (nods and waves), `bake`. Start each actor's first key near its first appearance
  (bake cost). The walk cache lives in `.walk_cache.json` (git-ignored).
- Smoke test: draw every 0.25 s with no errors. Then **stills review**: render stills at half scale every few
  seconds, build contact sheets, look at every beat, fix collisions, small text, empty frames, clutter. Repeat.

## 6. Sound, captions, proof, master

1. `tools/make_audio.py`: voice chain (high-pass 70 Hz, 3:1 compressor, gain, limiter 0.71), synthesised pad per
   act, cue-keyed SFX that match the world, ducking under the voice. Gate: −15 to −13 LUFS, true peak ≤ −1 dBTP.
2. `tools/captions_from_timing.py` → `captions.srt`.
3. **Dry run, then proof.** `PYTHONPATH=src .venv/bin/python -m mograph.dry_run --film projects/x/film.py` draws
   every frame at 0.15 scale in under a minute and must report 0 errors. Then the **proof** (540p, ~30 min on 4
   cores), then `audit_video.py`: gates 0 black, 0 freezes (≥ 1.4 s at −55 dB),
   0 low-motion runs ≥ 1 s. Read the contact sheet as well: empty frames and weak beats show up there.
   Then the **empty-screen gate**, `tools/empty_gate.py proof.mp4` (from `projects/pi_fraction/`): 0 runs of 0.6 s
   or more where, leaving out Pip and the map's corner, under 0.6 % of the frame is brighter than the background. The
   motion gates pass whenever Pip moves, so only this gate sees a bare stage behind a moving host.
4. Fix, re-render the affected segment, re-check, then the **1080p master** (CRF 18, ~2 h for 8.5 min). Audit it.
5. Review copies: 1080p CRF 24 and 720p (committed, each < 100 MB). The master is git-ignored; record its SHA-256.

## 7. Packaging

- Covers in the white-board style the owner liked (calculus v2 rules): one famous formula set huge in Latin Modern,
  one red heavy-italic provocation, one short tease or asterisk footnote, at most one film still, a white
  background, our teal mark left of YouTube's duration badge. Four cover/title pairs; a light-theme feed mock-up
  and a 160 px legibility strip. Titles are calm and do not repeat the cover. Run `title_lint.py` and report.
- `PACKAGING.md` (ranking, Test & Compare plan, description draft with chapters).
- Before upload, the owner runs prompt 5 of `CHANNEL_GROWTH_PLAYBOOK.md` section 9 (keywords, description, three
  hashtags, tags, pinned comment, end screen, publish time) with the film's measured chapters; Claude checks the
  answer against the film (no claim the video does not show) and merges it into `PACKAGING.md`.

## 8. Deliver

- `FINAL-QA-REPORT.md` (deliverables, checksums, every gate with its result, audit history, known limits, exact
  commands, render times) and `README.md`.
- Commit in logical steps on the working branch with the session trailers; push; never open a PR unless asked.
- Send the master, the cover feed mock-up and the QA report to the owner, with a short summary of what improved.

## 9. Feedback loop: what the audience data says (added 16 Nov 2026)

The owner reported the videos get almost no views. Craft alone cannot fix that; the next film must be decided by
the channel's own data. After every upload (wait 7 days), the owner asks YouTube Studio's AI (or exports Analytics,
Advanced mode, as CSV) for:
1. **Discovery:** per video, impressions, impressions CTR, views, average view duration; traffic sources (Browse,
   Suggested, Search, external); when impressions stopped.
2. **Retention:** per video, retention at 0:30, 1:00, 2:00 and the end; the three biggest drops and any spikes, with
   timestamps; the "typical retention" benchmark comparison.
3. **Audience:** other channels and videos they watch; what they search for (Research tab); new vs returning;
   country, age, device.
4. **Packaging:** which titles and thumbnails had the highest and lowest CTR.

How to use it: map every retention drop to the beat at that time in `audio/timing.json` and the shot list, and
record the cause in the lessons ledger. Low impressions means a topic and packaging problem, not a retention one.

The first data came back on 16 Nov 2026 and is in `CHANNEL_GROWTH_PLAYBOOK.md` section 8 (the last 10 long videos, our
two films among them, and the hyperbolic retention curve mapped to the narration). The prompt chain for Studio's AI,
from a trending idea to the thumbnail, title, hook and outline, is section 9 of that file.

Visual-first writing (YouTube's own guidance, which matches our audits): the picture leads and the voice annotates;
about 130–140 words a minute instead of the 170–185 of our recordings; a 1–2 s silence with a sound cue after each
"aha"; nothing static for more than 3 s. We can add those silences in the edit even to an existing recording, since
every visual is keyed to measured word times. Better still, write the script with the storyboard before the owner
records it (CLAUDE.md asks for the hook test before recording).

## 10. Structure blueprint for watch time (added 16 Nov 2026)

The owner collected this blueprint from YouTube Studio's AI. Every new script and storyboard follows it, and
`courses/calculus_visual_intuition/tools/structure_lint.py` checks it on `audio/timing.json` (planned or measured),
reported like `hook_lint.py`.

| Beat | When | Rule | How we build it |
|---|---|---|---|
| 1. Confirm the click | 0:00–0:20 | Show the title/thumbnail promise within 5 s and say it by 20 s. No greeting, no "this video is about", no agenda. | The cover's formula or picture is the first frame; Pip is already doing something to it. |
| 2. Stakes and open loop | 0:20–1:00 | Say why it matters or what breaks, then ask the question the ending answers. | Pip carries the question as a prop or "?" card; it comes back at the climax. |
| 3. Milestones | middle | 3–4 chapters, each harder than the last. A micro-payoff every 60–90 s. A pattern interrupt every 20–30 s. | Payoff = a formula clicks or a picture locks, with a sound cue and 1–2 s of silence. Interrupt = camera move, scale change, Pip action, colour flip or sound. Description chapters match the milestones. |
| 4. Bridges | between chapters | Each payoff raises the next question ("But that only works when…"). Never "Now let's move to part two", "Let's start with", "Let's see the…". | Pip carries an object from one chapter into the next (a transition he carries). |
| 5. Climax | near the end | Answer the cold-open question with all the pieces together. | Silence after the answer; Pip reacts. |
| 6. Handoff outro | last 15 s | No "I hope you enjoyed", "in conclusion", "that wraps it up", "leave your questions in the comments", "see you in the next one". Pitch the next problem as an open question, with a picture of it. | End screen hosted by Pip, pointing at the next video. A slogan goes on the end card as text, not in the voice (the owner decides). |

Pace: about 130–140 words a minute overall, with at least one pause of 0.8 s or more every 30 s (section 9).

**How our first three films score (16 Nov 2026, `structure_lint.py`):**

| Check | Calculus | Hyperbolic | Three slopes |
|---|---|---|---|
| S1 confirm by 0:20 | PASS ("A train's speedometer claims something impossible") | WARN: opens "This video is about hyperbolic functions" | PASS (question at 2.6 s) |
| S2 open loop by 1:00 | PASS (22 s) | PASS (17 s) | PASS (3 s) |
| S3 pace | FAIL 177 wpm | FAIL 183 wpm | FAIL 168 wpm |
| S4 pauses ≥ 0.8 s | WARN 2 (want 14) | WARN 2 (want 16) | WARN 0 (want 8) |
| S5 flat announcements | none | WARN at 0:26 and 4:01 | none |
| S6 wrap-up cues | WARN: spoken slogan at 6:59 | FAIL: "I hope you enjoyed this video", "leave them in the comments" at 8:16 | none |
| S7 handoff | PASS ("Next time: … what's the slope of speed") | WARN: none | WARN: ends on a recap |

What this means: the openers mostly work. The weak parts are the pace (no breathing room after payoffs) and the
endings. The calculus outro is the model to copy: a next-problem question, then a challenge for the comments.

**Fixing an existing recording without re-recording.** All visuals follow measured word times, so an edit can:
insert 1–2 s of silence after each payoff (shift every later cue by the same amount); cut a wrap-up or intro
sentence at its word boundary; and add a visual handoff over the end screen. Do this only as a new version (v2) in a
new render path, after the owner approves.

**Best route for new films.** The owner sends the topic first. Claude drafts the script and storyboard together
to this blueprint, runs `hook_lint.py` and `structure_lint.py` on the planned timing, and the owner records only
after both pass.

## 11. Lessons ledger (newest first; add one block per film)

**This Fraction Fakes π to 6 Decimal Places, film 2 of the map-of-maths series (6 Dec 2026, Claude's script).** The
owner recorded the script (Dan, 2:41, shorter than planned) and it was built at its natural length, 3:20, in one
world: the hub's fraction machine and the measuring game inside it.

Lessons:
- **A short recording: keep the natural length, do not pad.** The plan was 3:30. Dan read 433 words in 2:41.
  - The pause edit with `FILM_TARGET = None` (natural rhythm: chapter cards 2.4 s, payoffs 1.5 s, commas 0.28 s)
    added 28.1 s and landed on 3:20 at 138 words a minute, inside the 130–140 band.
  - Padding to 3:30 would have pushed the pace to 124 and stretched the payoffs. The Studio read puts the sweet spot
    at 3:00–5:30, so 3:20 costs nothing.
- **Fix a B1 failure in the script, not in the edit.** The first hook read three fractions aloud and failed B1 (31 s
  of spoken numbers in the first minute). The voice now names the idea ("fractions that converge on pi", "this one")
  and the screen carries the numbers: B1 6 s.
- **Show "forever" as a dive, not as a row of shrinking copies.** The square's game repeats: each leftover square is
  a copy of the last, 0.414 of its size and turned 135°.
  - The camera zooms 2.414× and turns −45° on each "two", so every copy fills the frame square-on, just as the first
    did, with its own smaller copy inside. Larger copies fade as the camera passes them.
  - The target spirals in on the copies' fixed point (the fixed point of the similarity that maps a square to its
    copy), so the path is smooth between levels.
  - Stroke widths are divided by the zoom and clamped, so lines stay as thick on screen at every level.
- **Draw thumbnails with the film's own kit.** `covers_fraction.py` draws on the film's `Ctx` at 2× with the same
  bloom, so each thumbnail is a frame of the film (A is frame one). Lay out a big formula from its measured width
  (`A.fm` returns its x range), not from a guess: the first try ran 355/113 into the ≠.
- **Check every label against Pip's spot in stills.** Two collisions only stills showed: the STOP stamp sat on Pip,
  and the end-screen formula sat on the clock. Pip stands in one place per shot; mark that box when placing labels.
- **Read the semantic contact sheet for empty frames, not only for collisions.** The proof passed every gate (0
  black, 0 freezes, 0 low-motion runs), yet the cue frames showed three near-empty moments:
  - the measuring game opened on a dark, empty bar for 3.5 s ("Measure pi with a stick");
  - the whole-steps bar was a grey smear at 540p;
  - 0.8 s of blank screen between the STOP and the square.

  The fixes: π's bar lit yellow with "π = 3.14159…", "how many sticks fit?" and the stick held up under it; a
  magnifier on the steps, "each 1/113"; the square starts drawing on the sentence's first word. A motion gate cannot
  see "nothing to look at" when Pip is moving: look at the cue frames.
- **Then make it a gate.** The first master still had two bare stretches the eye had missed: 1.0 s as the first
  chapter card left, and 1.75 s on "Next week…", the pitch itself (the ruler had faded before the clock came in).
  `tools/empty_gate.py` counts what is on screen besides Pip and the map, at 4 frames a second. Run on the old
  proof it finds all three gaps found by eye, plus these two; on film 1 it finds the two quiet beats its QA report
  lists, and three more. Fixed by overlapping each scene's exit with the next one's entrance; the master was rendered
  again (v2). Run the gate on the proof, before the master.
- **A film's own sound needs its own effects.** The machine got its own set (gears, a fraction rolling into the
  window, the jam), and the 292-piece comb a dense run of rising ticks; one whoosh per dive level ties the zoom to
  the "two, two, two".

**Walk a Circle in This City and π Comes Out as 4, film 1 of the map-of-maths series (5 Dec 2026, Claude's
script).** The owner recorded the script the same day (Dan, 2:53), and it was built to 3:30 in one world: the hub's
city, a chessboard, triangle streets and a number line.

Lessons:
- **Dry-run every frame before a long render.** The first proof crashed at 1:50.
  - The cause: an L^p point with p in the hundreds.
  - Stills at chosen times missed it, because p = ∞ had its own branch.
  - Drawing all frames at 0.15 scale, without bloom or post, in four workers takes about 20 s and finds such errors.
  - Lesson: run the dry run before every proof: `PYTHONPATH=src .venv/bin/python -m mograph.dry_run --film projects/x/film.py`.
- **Scale before a large power.** `cos^p + sin^p` and `|dx|^p + |dy|^p` underflow to 0 for large p. Divide by the
  larger term first. The same bug hit twice:
  - the π table read near 0 at the king's end and drew a stray line;
  - the outline crashed.
- **A route-walking Pip.** `world.Walker` walks Pip along any polyline, with the legs matched to the distance covered.
  - It uses two baked walks, one each way, and draws Pip at the route point.
  - It makes "Pip walks a circle" literal: the 32-block street route, an ordinary circle on a rope, the hexagon.
- **Keep Pip continuous across dissolves.** Put him in the same spot at the end of one shot and the start of the
  next, or move him under the chapter card. Otherwise two Pips show for the length of the dissolve.
- **Plan the words; let the edit set the length.** The recording came out 10 s short of the plan:
  - Dan's sentences took 11 % longer than the syllable model;
  - but his gaps were much shorter than the planned beats;
  - the pause edit's fill to `FILM_TARGET` added 24.9 s and landed on 3:30 exactly.
- **Put the thumbnails in the hook.** Each thumbnail is on screen in the first 27 s:
  - A, the walk round the diamond, at 0:00;
  - C, the counter, at 0:09;
  - B, the three circles, as the promise at 0:19.
- **Show the data as it is.** 557 of the 2,000 random rules are parallelograms, with π exactly 4.
  - A strip plot shows them as a solid column at 4.
  - That is true, and it backs "blocks give the most".
- **Scan the script against the aligner's dictionary before aligning.** "hexagons" was missing and stopped the first
  run. A word missing from the pronunciation list fails the whole alignment.

**Series follow-ups: film 1's script and thumbnails, two Shorts cut from the hub (5 Dec 2026).** When the owner asked
for the next steps, Claude did three things:
- wrote the script for film 1 (`projects/pi_city/`) for the owner to record;
- drew film 1's thumbnails from code;
- built two Shorts from the hub's existing recording.

Lessons:
- **A series film must go past the hub's chapter, not repeat it.** The hub already shows "the city where π = 4" in a
  minute. Film 1 adds:
  - the king's rule (π = 4 again);
  - the slide between rules (π dips to 3.14159 at straight lines, Adler and Tanton);
  - triangle streets (π = 3);
  - Gołąb's 3-to-4 range;
  - the one round rule.

  `verify_city.py` checks each claim, including 2,000 random rules for Gołąb's bound, before the owner records.
- **Search the competitors' thumbnails before drawing ours.** Every top "pi = 4" result frames it as a trick: a round
  circle in a staircase, a question mark. Ours say the opposite: a diamond on a street grid with a green tick, true
  under a different rule. The difference is the click.
- **Pip in a cover:** pose him mid-stride for a title that says "walk". Draw the frame with the legs apart from the
  walk rig, `pip_walking` in `covers_city.py`.
- **Shorts from a long film need no new recording.** Cut the long film's timeline into segments in hub seconds, then:
  - map Short time to hub time;
  - call the shot's own drawing functions under a 9:16 transform;
  - redraw only the panels as a tall column;
  - cut the balanced pre-make-up mix at the same seconds, then make up to −14 LUFS.

  Everything stays in sync with the measured words. See `projects/all_of_math/short_base.py`.
- **Shorts staging:**
  - Open on the payoff line, then rewind to the build.
  - End in a natural pause, so the last second is silent on the result.
  - Let a camera settle the hero object: big and high while the panel is empty, then down when the panel needs the
    room.
  - Leave the "why" that needs the long film's context to the related video.
- **Caption chunks across a join** must end before the next chunk starts, or two overlap for a frame or two.

**All of Math Explained in 8 Minutes With One Number, "The Atlas" (4 Dec 2026, Claude's script, the outlier attempt).**
Planned as an outlier (`series/map_of_maths/OUTLIER-PLAN.md`), scripted by Claude when the owner asked for the script,
recorded the same day (Dan, Friendly Relaxed, 6:59) and built to 7:42.
- The owner can skip Studio when Claude writes to an approved plan: the script passed `hook_lint` and `structure_lint`
  on planned timing, the owner recorded it as written, and alignment needed no transcript work (73 of 73 sentences
  forced, 84 % anchored). Spelling names for the voice (`SPELL`: Oiler, Ruh-loh, Zoo Chong-jur, Bar-bee-ay) worked; the
  timing keeps the spelled words, so `C.word_time` needs "oiler", and the captions map them back (`SHOW`).
- A script with many sentences and commas overshoots the target with the natural rhythm alone (+79 s here). The pause
  tool now has a fit step: it shrinks commas, clauses and plain gaps first and keeps the chapter and payoff beats
  (30.8 s in, 142 words a minute, film 7:42 under the title's 8 minutes).
- Check every on-screen number, including what code generates: a linear congruential generator's low bits alternate
  parity, so `x % 1000` pairs were never both even and the tally read 82 % where the voice says 61 %. `verify_hub.py`
  caught it before the proof; seeded `random.Random` gives 61.1 %. The thumbnail draft had the same kind of slip (the
  grid city's counter read 3.14159; it must read 4).
- Latin Modern has no Greek: pi comes from STIX (`atlas.fm`, key `pib`), or it silently vanishes.
- One world with a structural device (the map that grows, turns a sixth and lights the next region at every chapter,
  then sits in the corner) carries a 7-minute, six-topic film and pays the hook's seed (six sixths: 2 pi).
- The thumbnails are the first three seconds: the map (B) splits into the six tiles (A) with their counters (C).
- Rollers of constant width: sample the outline to get the top and bottom at any turn (the width stays exactly w);
  drawing the centroid's wavy path beside the plank's straight line shows "level" better than words.

**1/2 = 3, "The Lily-Pad Clock" (28 Nov 2026, Studio's script word for word).** Built from the owner's ElevenLabs
recording (Dan, Friendly Relaxed, 3:02) of Studio's package 4 outline (from hook version 2); the owner asked to keep
improving the stick-figure involvement that worked in the determinants film.
- On the proof: Pip on screen 98 %, moving 92 % of that, the most of any film so far; one actor per scene beat
  (five Pips in the climax shot), each with one job, kept the frames busy without clutter.
- Check what was recorded before aligning: free recognition of the last minute showed Studio's last beat (the next
  video's pitch) was not in the file, and that the one wrong line (p3) was recorded as written. Unrecorded lines move
  to `NOT_RECORDED` in `script_source.py`, so `check_script.py` still proves Studio's whole text while the timing and
  captions use what was spoken. The film then ends on the recorded question, which serves as the open problem.
- Pip's body is the arithmetic: one hop is one step on a ring of pads, by ones to add, by twos to multiply by two, and
  round and round when no hop lands on 1. `pond.Hopper` drives him between any two points through one offset channel,
  with anticipation, stretch and landing squash, and the six landings in chapter 3 fall on the six spoken numbers.
- The rig draws its contact shadow on the ground line it was built with. An actor who moves up and down the screen
  (pads at the back and front of a ring) needs his own shadow on the surface under him (`pond.draw_pip`).
- A canvas clip at the waterline sinks Pip cleanly (no painted water patch over him).
- When the actor stands at the back of a set, he rises into the title zone: keep formulas on a side board then.
- The recursion trap came back: a look-at target used Pip's own hand (the thrown knife). Never build a look target
  from `hand_w` of the same actor; use a fixed point.
- Natural pauses (no length asked) gave 25.5 s, about one long pause every 25 s; seven got a plucked motif, the chapter
  breaks a riser. The mix again needed make-up gain (+1.8 dB) to reach −14 LUFS.
- The hook lint FAILs a hook built on a school-level object with a deep why (1/2 = 3): it counts the numbers as
  arithmetic. The manual 30-second test is the gate there (`analysis/RETENTION-PLAN.md`).
- The owner's chosen cover image did not reach the session; cover A was built from Studio's description of it, and
  the owner was asked to send the image again.

**Determinants, "The Flipping Sheet" (27 Nov 2026, Studio's script word for word).** Built from the owner's
ElevenLabs recording (Dan, Friendly Relaxed, 2:26 raw) of Studio's package 2, hook version 1 and outline. The owner
asked for 3:30, with the extra time spread evenly after the hook and not parked on the end screen.
- The retention data set the plan: average view duration sits near 80 to 110 s whatever the length (chain rule 3:14,
  Riemann 3:15, inverse trig 4:51), so 3:00 to 3:30 keeps the percentage up. Keep the hook tight and slow down after
  the first 30 s, when the viewer has chosen to stay.
- `insert_pauses.py` target mode now freezes the hook (no added time before 0:28) and spreads the rest by weight and
  cap per kind (chapter 3.0 / 5.0 s, payoff 2.0 / 3.6 s, question, other, clause, comma, beat). 51.8 s went in: 3.1,
  7.5, 11.6, 9.8, 8.3, 9.1 and 2.5 s per 30 s. A gap already longer than its target must count as its own target
  (`tgt = max(tgt, gap)`), or the stretch falls short.
- Long pauses must sound like music, not dead air: `make_audio.py` puts a short plucked motif from the current chord in
  every pause of 1.3 s or more after the hook (26, spread 5, 6, 4, 5, 4, 2 per 30 s), on top of the bed that swells as
  the ducking releases. The end screen gets two outro bars and one resolving chord that fades: no stretched tail.
- Many pauses pull the integrated loudness down (raw mix −15.6 LUFS with the usual voice gain). The mix now measures
  itself and adds make-up gain to −14 LUFS before the limiter.
- Two Pips: Flat Pip is printed on the sheet and drawn through the matrix as a homography, so shear, flip and collapse
  are the true images; the host does the physical jobs (a rope pull, scissors, a fist for the right-hand rule, a
  somersault, a haul, a crank). Guard the homography near det 0.
- The owner's AI thumbnail had maths errors (a curved grid, a shape off the grid, no visible flip); it was rebuilt from
  code with the same layout. Check any AI cover's maths before it ships.
- The voice spells symbols ("two D"); the captions map them back to 2D and 3D.
- The proof sweep found what stills missed: a chip column clipping a vector label once the sheet tilts, and a chapter
  card over a near-empty stage (now the flat parallelogram waits there for u to lift it). Fill every interlude with the
  bridge object.
- Point the scratch smoke test at the current film before running it: one run tested the previous film.

**Inverse trig, "The Reverse Circle" (24 Nov 2026, Studio's script word for word).** Built from the owner's ElevenLabs
recording (3:55.6) of Studio's hook version 1 and outline; the owner asked for richer stick-figure animation and
natural pauses.
- Pip is upgraded in `projects/inverse_trig/pip2.py`, on rig v3 without changing it: a face (eyes that follow his look
  target, blinks, brows, mouth, ten expressions), reaction marks, hops with squash and stretch, a scarf for secondary
  motion, a slide, and mounts (round a circle, along any line, flips between surfaces; a mirrored twin draw). On the
  proof: on screen 88 %, moving 91 % of that, large 34 s (Riemann: 83 %, 84 %, 22 s).
- The strongest beats are the ones where Pip's body is the maths: the arc he walks is the angle, his feet on x = 1 are
  the slope, his twin on the right half is sin⁻¹(sin x), his leaps shrink along the partial sums.
- A natural rhythm needs silences by meaning, not one length: the recording had 0.33 s between every pair of
  sentences and almost nothing at commas. `insert_pauses.py` now sets chapter interludes, payoff silences, question
  beats and comma or dash breaths, and cuts only at the quietest measured 20 ms below −50 dBFS (5 breaks were skipped
  for lack of one): 81 edits, 40.4 s.
- `spell()` must not touch cue tags: the digits in `[[x22]]` were spelled out and the cue vanished.
- `C.word_time` returns the first match: "five" in "zero point five" came before "five hundred ten"; pass `nth`.
- A look-at target must never depend on the actor's own joints (Pip looking at his own hand recursed forever).
- On a circle mount, a pose change moves the feet through the pivot lock: a meter read 22.98 instead of 22.37 after
  Pip arrived. Hold displayed values from the arrival, and keep blends into a new pose short.
- When the owner keeps a question the film never answers (h6), the screen can answer it in one chip at the moment it
  breaks ("above 1, the beam misses the circle").

**Riemann trap (22 Nov 2026, Studio's script word for word, a news film).** Built from the owner's Dan recording
("Upbeat Dynamic and Friendly", a new voice) of Studio's hook version 2 and outline about the 20 Nov 2026 claimed proof.
- A news film starts with research: check the claim, the community statement and Clay's rules from primary sources
  before Studio writes, and put "as of" dates on screen (the status board says "as of 22 Nov 2026").
- Studio wrote 383 words and said 535; Dan read them in 2:37 (146 words a minute). The owner wanted at least 3:10:
  `insert_pauses.py` has a target-length mode (3.2 s music interludes at chapter starts, 1.8 s after payoffs, the hook
  kept tight) and stretched the narration to 3:00 (film 3:15) without touching a word. The interludes carry the chapter
  cards and give YouTube chapters clean starts.
- The music bed is synthesised in `make_audio.py` (sines and filtered noise, common chord loops, 96 BPM), ducked
  11 dB under the voice. `audio/MUSIC-PROVENANCE.md` records that nothing is sampled, for any Content ID dispute.
- The voice's hook never names its subject (hook lint A2: first named at 0:49). When the owner keeps the words, name
  it on screen early: "of the Riemann Hypothesis" under the CLAIMED PROOF stamp at 0:09.
- Heavy maths goes in a precompute (`tools/precompute.py`: 100 zeros, each zero's wave in Riemann's formula, |zeta| on
  the strip) into `data/rh_film.json`; the renderer only reads. Guard poles in a grid: zeta(1) crashed the first run.
- Tie the data to the actor: the progress bar's green fill follows Pip's feet (`pip.root(t)`), so the push, the
  notches and the voice stay in sync without separate keys.
- A heatmap on a log scale with a linear ramp washed out (most of the strip was bright). A 4-stop ramp that puts
  typical values at mid teal makes the zeros' valleys read.
- Leave headroom for the biggest curve: the x^0.75 wave first ran over the labels; the plot was shortened and the
  labels moved above it.
- Where the voice is loose, the screen carries the truth: "every logical step" for "syntax", Clay's rule in three
  steps for "two full years of publication", the off-line dot labelled Re(s) = 0.75 (hypothetical).

**Chain rule gears (20 Nov 2026, Studio's script word for word).** Built from the owner's Joseff Novak recording
("Calm and Professional" preset) of Studio's package 3, hook version 2 and outline.
- The 520-word cap worked: Studio wrote 432 words. This voice preset read at 144 words a minute (the earlier Joseff
  recordings ran at 163), so the structure lint passed on pace for the first time; the plan (0.18 s a syllable)
  undershot by 14 s. Plan per voice preset, not per voice.
- The owner recorded every queried line as written. When the voice is loose (du/dx called "the gear radius", u
  called "a speed", "calculus jams" on curved space), the screen shows the true relation (r1/r2 at the contact; u on
  the middle gear) and draws the voice's image without putting a false claim in text.
- Cue tags must never equal a sentence id: `C(name)` looks up tags first, so a tag "g1" in the hook hid sentence g1.
- One gear train in `gears.py` (60, 30, 6 teeth) carried the hook, the climax and both covers; the middle gear's
  teeth cancel (60/30 x 30/6 = 60/6), which is the chain rule's du cancelling, shown honestly.
- Meshing: a tooth of gear a at theta + d meets gear b at theta + pi - d (n_a / n_b); put b's gap there. The first
  cover formula put tooth on tooth; crop the mesh at 4K to check.
- Elliptical gears at eccentricity 0.5 read as round on screen; 0.6 with a faint pitch ellipse reads. Check that a
  shape reads before keeping a parameter, then re-run `verify_math.py`.
- The quarter-second smoke test missed a crash on the first frame after a hard cut (a helper returned None while its
  fade-in alpha was 0). Smoke-test every frame within 1.5 s of each shot change.
- The proof had 11 low-motion runs (a number line before the walk, the machine boxes, the end screen). A thin line
  drawing in is not motion; lit segments in sequence, tokens flowing, a breathing slot border are. Segment audits use
  the segment's own median: re-check re-rendered segments against the full film's threshold.

**Signed area (16 Nov 2026, Studio's script word for word).** Built from the owner's Joseff Novak recording of
Studio's chosen hook and outline.
- The planner's 0.205 s a syllable still ran long: 613 words were planned at 4:13 of voice and recorded in 3:41.
  Joseff Novak reads about 12 % faster; plan this voice at about 0.18 s a syllable. Both recordings ran at 163 words
  a minute.
- `freezedetect` compares whole frames: small moving things (thin road dashes, a 2 px engine shake) do not break a
  freeze. A hold needs motion over a real area: the car driving into place, light pulses, a breathing glow.
- One exact curve for every number (`curve.py`) made the covers, the screens and the narration agree; when the
  script's numbers and a chosen cover disagree, relabel the cover, never the owner's script.

**Trig shortcut (16 Nov 2026, scripted before recording, then built).** The first film planned from the Studio prompt chain.
- Review everything Studio's AI writes as a draft: its outline never delivered the shortcut its own title promised,
  and it had maths errors (the tangent "shoots to infinity" at 0°, the sine "leaves the circle").
- AI-generated covers need a maths check: the chosen image's table had sin 45° = 1/2, tan 45° = √2, tan 60° = √3/2 and
  "tat 20°". Rebuild the design in `covers.py` with values from `verify_math.py`.
- Put a check in `verify_math.py` for every geometric sentence, not only every number: it caught a wrong sentence in
  the first draft ("the point at 30° sits halfway up a hexagon side" is only true with the corners at ±30°).
- Plan the pace with the voice's real speed: the planner modelled Liam at Speed 0.88 plus the payoff silences, which
  took the planned pace from 161 to 141 words a minute without cutting more content.
- Check the channel for older videos on the same topic before committing (two trig videos exist; see
  `research/STUDIO-AI-REVIEW.md`).
- **Built 16 Nov** from the owner's recording (Joseff Novak, 3:52). Aligning to a known script took 2 minutes: 42/42
  sentences forced, 81 % of tokens anchored, no transcript reconstruction. Use word ids as `C.word_time` strips
  apostrophes ("hexagons") and keeps hyphens ("sixty-degree").
- ElevenLabs kept most planned pauses, but the read still ran at 163 words a minute; inserting the payoff silences
  (`tools/insert_pauses.py`, 10 cuts at sentence gaps, 5.4 s) took it to 159. To reach 140 next time, write about
  540 words for a 4-minute film rather than counting on the Speed setting.
- A rider on top of the moving point (a cart under Pip's feet) keeps the sine leg visible; a hanging gondola would
  cover it.
- Deep zoom-outs (the tangent racing to 573) need an explicit projection with constant line widths and screen-space
  labels; `kit.cam` scales strokes away.
- Fast camera moves smear text into triple images with the 3-sample blur: keep pans and zooms at 1–2 s or longer.
- The proof's audit caught a 1.47 s freeze on a held picture (the parallel lines) and a 1.0 s low-motion run (the
  45° hold); travelling light pulses and a breathing fill fixed both. Every hold needs something moving.

**Three slopes (4 Nov 2026).** The owner asked for Pip to hold attention the way Median's figure does (38 % screen
time, stagehand and typesetter roles, close-ups, callbacks).
- Design Pip's jobs at the same time as the maths, in the shot list: one prop that *is* the maths (the slope
  plank), riding the moving point, throwing the decisive piece into each formula on its word, flipping cards and the
  board. Result on the proof: Pip on screen 99 %, moving in 85 % of it, close-ups about 44 s.
- Riding and jumping: use one actor per phase (part A rides, part B works on the deck) instead of stacking
  offsets on one walk table; `fair.base_root()` gives the walk-table position for terrain-following offsets (the ln
  hill, the tightrope).
- At zoom 1.0 a wide world makes Pip and the maths small; frame each act at 1.15–1.3 and widen only when the
  content needs it (the ln hill). Check both frame edges for the wheel, labels and Pip.
- The character hides what sits under him (the cart over the gain triangles): draw such maths after the actor and
  put value tags beside it.
- Sweep stills every ~4 s across the whole film after the per-act reviews; it caught overlaps the act reviews
  missed.
- Transcript: JSGF alternatives plus an allphone decode settled 45 of 47 unclear windows; record the rest and ask
  for the script text.

**Hyperbolic functions (3 Nov 2026).** Audience data (16 Nov, `CHANNEL_GROWTH_PLAYBOOK.md` section 8): 20% viewed,
54% gone by 0:30, ~6% at the end. The drops sit on the agenda opener, a repeat construction read aloud in full, a
side note right after a payoff, and the wrap-up lines; the rewatches sit on pictures that define something and on
the cos x = cosh(ix) climax.
- Never open with an agenda; never read a long formula aloud when the screen can show it; no side notes after a
  payoff; no wrap-up lines.

- The proof's contact sheet revealed weak beats the stills review missed (empty first seconds of a shot, small
  corner formulas); always read it.
- A freeze hides where a formula waits for the narration; build formulas word by word.
- Morphs between conics need exact sampling at the ellipse ends, or the circle shows gaps.
- End-screen slots must stay clear of the character and scenery.
- Labels must be checked against moving points over the whole sweep, not one still.

**Calculus (1–2 Nov 2026).** Audience data (16 Nov): the channel's best AVD of the last ten (2:11 of ~7:09) but a
1.93% CTR, as "Why 0/0 Isn't Impossible: The Speedometer Secret".

- First thumbnails were "not impressive": heroes must be famous formulas shown broken or questioned (v2 rules).
- Plots in the left two thirds left the right third empty; compose to the centre.
- Labels at 20–26 px are unreadable on phones; 30 px minimum.
- Cards and panels pile up; one focal element at a time.
- Near-freezes on an empty pre-roll and a static end screen; every shot starts moving and every hold drifts.
