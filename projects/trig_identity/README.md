# Class 10 Trig Identities: One Picture Solves 4 Board Questions

Plan stage, 2026-10-24. Built from vidIQ idea 3 ("the identity CBSE asks every year, proved
visually"), which the owner pasted and asked to build. Owner-facing plan (Claude Doc):
https://claude.ai/artifact/3CXjyaBy13VgegBKZXjGfP

**Status:** script v1 and thumbnails A/B/C delivered for review; waiting for the owner's approval
and recording. No film yet.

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
| Thumbnail source | `plan/thumbnails.py`, `plan/downsample.py` (commands in the docstring) |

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
