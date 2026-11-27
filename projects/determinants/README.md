# Determinants (film 6 on the Studio route)

**Status (27 Nov 2026): film v1 built, waiting for the owner's review. Not published.** "Determinants Are Way Weirder
Than You Think" (Studio package 2, hook version 1), from Studio's voice-over word for word (379 words), on the owner's
ElevenLabs recording (Dan, Friendly Relaxed). The film runs 3:30.0 as asked: the hook is kept tight and 51.8 s of
pauses are spread evenly after it; the end screen is 12 s. See `FINAL-QA-REPORT.md`.

| File | What it is |
|---|---|
| `research/studio_voiceover.txt` | Studio's text as pasted, for the word-for-word check |
| `research/STUDIO-AI-REVIEW.md` | the last three films' retention read, the length, the queried lines with their smallest fixes, Studio's on-screen notes corrected, the gates |
| `script_source.py` | Studio's voice-over word for word, with cue tags |
| `audio/ELEVENLABS-SCRIPT.md` | the recording script, six blocks |
| `design/STORYBOARD.md` | the beats with planned times, the world, and the two Pips' jobs |
| `tools/check_script.py`, `tools/verify_math.py` | the word-for-word check; 26 computed checks and 7 NOTE lines |
| `covers_det.py` | the thumbnails (`renders/determinants_v1/covers/`) |
| `PACKAGING.md` | the evidence, the title, the covers and the test |
| `audio/narration_v1.mp3` | the owner's recording; `audio/narration_edit.wav` is it with the pauses inserted (`audio/pause_edits.json`) |
| `audio/timing.json` | measured word times after the pauses (`tools/align_anchor.py`, `tools/insert_pauses.py`) |
| `sheet.py` | the Flipping Sheet kit: grids, signed parallelograms, Flat Pip drawn through the matrix, views in 3D, props |
| `film.py`, `sh_hook.py` … `sh_next.py` | the film and its six shots |
| `tools/make_audio.py` | the mix: voice chain, the generated music bed with pause motifs, effects (`audio/MUSIC-PROVENANCE.md`) |
| `captions.srt` | 44 cues from the measured word times |
| `FINAL-QA-REPORT.md` | deliverables, gates, Pip's presence, review history, commands |
| `kit.py`, `film_base.py`, `hk.py`, `pip2.py`, `labels_base.py`, `covers.py`, other `tools/*` | copied from the inverse trig film (`pip2.py` adds somersaults) |
