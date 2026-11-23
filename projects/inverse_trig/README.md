# Inverse trigonometric functions (film 5 on the Studio route)

**Status (24 Nov 2026): film v1 built, waiting for the owner's review.** "The Visual Proof That Makes Inverse Trig
Obvious", 4:51, from the owner's recording of Studio's script word for word, with a natural rhythm of pauses, a
synthesised music bed and an upgraded Pip (`pip2.py`). All master gates pass (`FINAL-QA-REPORT.md`); chapters and
the description are in `PACKAGING.md` section 12. The π/4 film is packaged as the next video (`covers_pi4.py`,
`PACKAGING.md` sections 8–9).

| File | What it is |
|---|---|
| `research/RESEARCH-DOSSIER.md` | topic gate, search demand, competition and the gap, learner sticking points, the maths, history, the recommended angle and spine, titles, thumbnail, pre-filled Studio prompts, sources |
| `research/compute_inverse_trig.py` | every number the film might show, computed with mpmath and checked (43 checks) |
| `research/inverse_trig_numbers.json` | the computed values |
| `script_source.py` | Studio's voice-over word for word, in on-screen notation, with how the voice says each piece of maths |
| `research/studio_voiceover.txt` | Studio's text as pasted (LaTeX), for the word-for-word check |
| `research/STUDIO-AI-REVIEW.md` | the queried lines with their smallest fixes, and the gates |
| `audio/ELEVENLABS-SCRIPT.md` | the recording script, fully spelled, seven blocks |
| `design/STORYBOARD.md` | Studio's beats with planned times, the world, and Pip's jobs |
| `tools/check_script.py`, `tools/verify_math.py` | the word-for-word check; 24 computed checks and 7 NOTE lines |
| `covers.py`, `covers_pi4.py`, `covers_reverse.py` | the three packaging rounds (`renders/inverse_trig_v1/`) |
| `pip2.py` | Pip upgraded on rig v3: face and expressions, reaction marks, hops, scarf, slides, circle and line mounts, flips, a twin |
| `reverse.py` | the Reverse Circle kit: the circle, beams, arcs, chips, formula type (with a radical sign), chapter cards |
| `film.py`, `sh_hook.py` … `sh_next.py` | the film: seven shots keyed to measured word times |
| `tools/insert_pauses.py` | the natural rhythm: silences by meaning, cut at measured quiet points |
| `tools/make_audio.py`, `audio/MUSIC-PROVENANCE.md` | the mix: voice chain, synthesised music bed, effects keyed to Pip's actions |
| `FINAL-QA-REPORT.md` | deliverables, checksums, every gate, Pip's measured presence, commands |
