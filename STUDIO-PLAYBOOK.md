# Studio playbook: how we make a long video from the owner's narration

This is the working memory of the production process the owner and Claude have built across the calculus,
hyperbolic functions and three-slopes films (1–4 Nov 2026). **Read it before starting a new video**, follow it,
and update its lessons ledger at the end of every film. The owner asked that this process is never lost.

Related standards still apply: `AGENTS.md`, `LONGFORM_RULES.md` (hook test), `RIGOROUS_STEM_VIDEO_SYSTEM.md`.

## 0. What the owner sends and expects

- **Input:** an ElevenLabs narration MP3 (voice "Liam – Energetic Social Media Creator"), usually with no script
  text; sometimes a reference video from Median (a Vietnamese maths channel) to learn editing from.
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
- `hook_lint.py` on `timing.json`. The narration is already recorded, so a FAIL is reported, not "fixed" by
  cutting the owner's words; suggest the re-record line.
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
3. **Proof first** (540p, ~30 min on 4 cores), then `audit_video.py`: gates 0 black, 0 freezes (≥ 1.4 s at −55 dB),
   0 low-motion runs ≥ 1 s. Read the contact sheet as well: empty frames and weak beats show up there.
4. Fix, re-render the affected segment, re-check, then the **1080p master** (CRF 18, ~2 h for 8.5 min). Audit it.
5. Review copies: 1080p CRF 24 and 720p (committed, each < 100 MB). The master is git-ignored; record its SHA-256.

## 7. Packaging

- Covers in the white-board style the owner liked (calculus v2 rules): one famous formula set huge in Latin Modern,
  one red heavy-italic provocation, one short tease or asterisk footnote, at most one film still, a white
  background, our teal mark left of YouTube's duration badge. Four cover/title pairs; a light-theme feed mock-up
  and a 160 px legibility strip. Titles are calm and do not repeat the cover. Run `title_lint.py` and report.
- `PACKAGING.md` (ranking, Test & Compare plan, description draft with chapters).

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

Visual-first writing (YouTube's own guidance, which matches our audits): the picture leads and the voice annotates;
about 130–140 words a minute instead of the 170–185 of our recordings; a 1–2 s silence with a sound cue after each
"aha"; nothing static for more than 3 s. We can add those silences in the edit even to an existing recording, since
every visual is keyed to measured word times. Better still, write the script with the storyboard before the owner
records it (CLAUDE.md asks for the hook test before recording).

## 10. Lessons ledger (newest first; add one block per film)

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

**Hyperbolic functions (3 Nov 2026).**
- The proof's contact sheet revealed weak beats the stills review missed (empty first seconds of a shot, small
  corner formulas); always read it.
- A freeze hides where a formula waits for the narration; build formulas word by word.
- Morphs between conics need exact sampling at the ellipse ends, or the circle shows gaps.
- End-screen slots must stay clear of the character and scenery.
- Labels must be checked against moving points over the whole sweep, not one still.

**Calculus (1–2 Nov 2026).**
- First thumbnails were "not impressive": heroes must be famous formulas shown broken or questioned (v2 rules).
- Plots in the left two thirds left the right third empty; compose to the centre.
- Labels at 20–26 px are unreadable on phones; 30 px minimum.
- Cards and panels pile up; one focal element at a time.
- Near-freezes on an empty pre-roll and a static end screen; every shot starts moving and every hold drifts.
