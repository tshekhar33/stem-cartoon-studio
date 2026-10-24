# Class 10 Trig Identities: One Picture Solves 4 Board Questions

Plan stage, 2026-10-24. Built from vidIQ idea 3 ("the identity CBSE asks every year, proved
visually"), which the owner pasted and asked to build. Owner-facing plan (Claude Doc):
https://claude.ai/artifact/3CXjyaBy13VgegBKZXjGfP

**Status:** plan approved by the owner 2026-10-24 ("yeah lets build it"). The 16 chapters are
built and render cleanly on estimated timings (`analysis/voiceover_est_word_timings.json`, 15.3
characters per second, 333.8 s of voice) while the owner records **script v2** as Liam. v2 (2026-10-24,
after the owner's vidIQ review) adds one closing line, "One rectangle, area one, four board
questions.", shown as a recap row of the four board questions; the half-angle section is tagged
"TOPPER BONUS" on screen. When the MP3
arrives: copy it to `public/audio/voiceover_elevenlabs_liam_v1.mp3`, set `PAUSES` in
`tools/insert_pauses.py` (about 5 s of silence before "Divide by sine A." for the countdown), align
with `tools/align_voiceover.py`, re-check `CUE-OVERRUN` lines, then render the 480p proof.

## Decisions

- Identity: the pair cosec θ ± cot θ (and its twin sec θ ± tan θ), not sin²θ + cos²θ = 1, which
  every Class 10 student already knows and which the channel's one-circle video covers.
- Picture: a right triangle with the side opposite θ equal to 1, so the hypotenuse is cosec θ and
  the base is cot θ. Pythagoras leaves an L-shape of area 1 between the cosec and cot squares; cut
  and moved, it is a rectangle with sides cosec θ + cot θ and cosec θ − cot θ, area always 1.
- Length: one ElevenLabs generation (under 5,000 characters), about 5:30 of voice. Long-form only.
- Title claim limited to what was verified: four board questions (2015, 2015, 2016, 2019).

## Files

| Item | Where |
|---|---|
| Script v1 (4,877 characters, 16 paragraphs) | `script_v1.txt`, copied to `/mnt/project-files/trig_identity/script/trig_identity_script_v1.txt` |
| Thumbnails A (recommended), B, C + feed check | `plan/ti_thumb_*_v1.png`, copied to `/mnt/project-files/trig_identity/plan/` |
| Script v2 (4,924 characters; record this one) | `script_v2.txt`, copied to `/mnt/project-files/trig_identity/script/trig_identity_script_v2.txt` |
| What is on screen per paragraph (review only, never recorded) | `script_v2_on_screen.md`, copied to `/mnt/project-files/trig_identity/script/trig_identity_v2_on_screen.md` |
| Title, description, chapters (estimated), tags, pinned comment | `packaging/PACKAGING.md`, copied to `/mnt/project-files/trig_identity/publish/PACKAGING.md` |
| Thumbnail source | `plan/thumbnails.py`, `plan/downsample.py` (commands in the docstring) |
| Scenes (16 chapters, narration-locked clock) | `src/scenes_a.py` (S01–S06), `src/scenes_b.py` (S07–S11), `src/scenes_c.py` (S12–S16); shared parts in `src/components.py`, colours in `src/theme.py` |
| Timing without audio | `tools/estimate_timings.py` writes `analysis/voiceover_est_word_timings.json`; `src/timeline.py` uses the aligned file instead once it exists |
| Test render (360p, all chapters) | `RES=640,360 JOBS=8 tools/render_chapters.sh OUT/test360`, stills with `~/.venv-manim/bin/python tools/stills.py OUT/test360 out.png t1 t2 ...` |

## Board questions in the script

| Question | Asked in |
|---|---|
| If cosec θ + cot θ = p, prove cos θ = (p² − 1)/(p² + 1) | CBSE Term-1 2016 |
| If sec θ + tan θ = p, show sec θ − tan θ = 1/p | CBSE Term-1 2015 |
| (sin A − cos A + 1)/(sin A + cos A − 1) = 1/(sec A − tan A) | CBSE Delhi Set-I 2019; NCERT Example 12 |
| (cot θ − cosec θ)² = (1 − cos θ)/(1 + cos θ) | CBSE Term-1 2015; NCERT Ex 8.3 Q4(i) |
| (cos A − sin A + 1)/(cos A + sin A − 1) = cosec A + cot A | CBSE Sample Paper 2017-18 Q27; NCERT Ex 8.3 Q4(v) |
| 1/(cosec θ − cot θ) − 1/sin θ = 1/sin θ − 1/(cosec θ + cot θ) | year not verified; searched by name on YouTube |

Year labels come from IIT Kanpur's SATHEE board-question bank (links in the plan doc). Every
identity was checked numerically at ten angles from 1° to 90°, along with
cosec θ ± cot θ = cot(θ/2), tan(θ/2) used in the last beat.
