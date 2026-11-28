# 1/2 = 3 (film 7 on the Studio route)

**Status (28 Nov 2026): film v1 built, waiting for the owner's review. Not published.** "1/2 = 3 (And It's Not A
Trick)" (Studio package 4), from Studio's outline voice-over word for word, on the owner's ElevenLabs recording (Dan,
Friendly Relaxed, 3:02; Studio's last beat was not recorded, so the film ends on its open question). The film runs
3:44 with natural pauses. See `FINAL-QA-REPORT.md`.

| File | What it is |
|---|---|
| `research/studio_voiceover.txt` | Studio's text as pasted, for the word-for-word check |
| `research/STUDIO-AI-REVIEW.md` | which text is the script, the length, the queried lines with their smallest fixes, Studio's on-screen notes checked, the lints |
| `analysis/RETENTION-PLAN.md` | the manual 30-second test, tiers, a good student's wrong answers, payoffs |
| `script_source.py` | Studio's voice-over word for word, with cue tags |
| `script_timing.md`, `audio/timing.planned.json` | planned timing at Dan's measured pace (about 3:05 of narration) |
| `audio/ELEVENLABS-SCRIPT.md` | the recording script, six blocks, with the one fix ready to paste under act 5 |
| `design/STORYBOARD.md` | the Lily-Pad Clock world, the beats with planned times, Pip's jobs |
| `tools/check_script.py`, `tools/verify_math.py`, `tools/check_elevenlabs.py` | the word-for-word check; 26 computed checks and 10 NOTE lines; the recording-script check |
| `covers_half.py` | the covers A, B, C (`renders/half_is_three_v1/covers/`) |
| `PACKAGING.md` | the evidence, the covers, title options, the test |
| `audio/narration_v1.mp3`, `audio/timing.json` | the owner's recording (git-ignored) and its measured word times after the pauses |
| `pond.py` | the Lily-Pad Clock kit: the pond, the ring of pads, the Hopper that moves Pip pad to pad, his shadow, the props |
| `film.py`, `sh_hook.py`, `sh_clock.py`, `sh_half.py`, `sh_six.py`, `sh_answer.py` | the film and its five shots |
| `tools/make_audio.py` | the mix: voice chain, the generated music with pause motifs, effects (`audio/MUSIC-PROVENANCE.md`) |
| `captions.srt` | 57 cues from the measured word times |
| `FINAL-QA-REPORT.md` | deliverables, gates, Pip's presence, review history, commands |
| `kit.py`, `film_base.py`, `hk.py`, `pip2.py`, `labels_base.py`, `covers.py`, other `tools/*` | copied from the determinants film |
