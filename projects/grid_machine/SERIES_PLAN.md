# The Grid Machine: series plan (Facebook Reels, 7 episodes)

Class 10 (pairs of linear equations) to Class 12 (matrices and determinants), presented by Pip. The series question:
**one small number, a₁b₂ − a₂b₁, knows the answer.** In Class 10 it decides whether two lines meet. In Class 12 it is
the determinant: how much the grid machine scales every square, whether it flattens the sheet, and whether it flips it.

Built on the reel research in `reports/Reel hooks retention playbook.md`. The earlier series (Chasing Pi, Odds That Lie)
lost viewers because their house rules closed the loop in the first seconds: the answer by 3 s, a headline that stated
the claim, "Previously" at 3–7 s, "Your turn" after the answer, and "Part N tomorrow". The rules below reverse that.

## Status
| Ep | Folder | Hook (frame 0 question) | Payoff | Next | Status |
|---|---|---|---|---|---|
| 1 | `ep1_never_meet` | Which one never meets black? RED · BLUE | a₁b₂ − a₂b₁ = 0: red is parallel; blue meets at (−36, 25) | the zero that flattens the grid | Pilot: preview, then master for owner review |
| 2 | — | The machine flattens the sheet: where did the area go? | det [[2,3],[4,6]] = 0: every point lands on y = 2x; area 0 | every square grows by the same amount: how much? | Planned |
| 3 | — | Area 1 → ? 3? 5? 7? (M = [[2,1],[1,3]]) | 2·3 − 1·1 = 5 | Pip swears a square shrank | Planned |
| 4 | — | Shear [[1,1],[0,1]]: smaller, same or bigger? | base 1 × height 1; det 1 | the machine says area −1 | Planned |
| 5 | — | Flip [[0,1],[1,0]]: area = −1? | size unchanged, orientation flipped | two machines: add or multiply? | Planned |
| 6 | — | ×2 then ×3: total ×5 or ×6? | det(AB) = det A · det B = 6 | can the machine run backwards? | Planned |
| 7 | — | Run the machine backwards: which sheets can't be undone? | Cramer's rule: x = (c₁b₂ − c₂b₁)/det; Ep 1's blue pair gives (−36, 25) again; det 0 can't be undone | (series end: the first frame of Ep 1) | Planned |

All maths in the hook bank is checked: determinants 0, 5, 1, −1 and 2 × 3 = 6.

## Channel evidence after Ep 1 v1 (2026-11-16)
Winners (Thales 120K, i^i 237K, water 149K, a²−b² 86K, "Trig Click" 1M on Facebook) versus losers (co-functions, cosine
rule, Trig Table Part 3, Pi Part 2):
- **Winners:** one visual surprise a non-student would stop for; the animation is the hook, moving at frame 0; meaning shown as motion; one punchline; 41–54 s; standalone.
- **Losers:** syllabus or test-prep framing; static text or a formula first; algebra read aloud; sequels; 59–66 s.

Rules added for this series:
- Pick the reveal first, then find the syllabus link. The link goes in the post caption, not the hook.
- About 100–115 words per 60 s, with silent animation beats.
- No arithmetic read out over a static screen: show it as tiles, cuts or rotations.
- No "N/7" tag and no "NEXT" chip.
- End on a loop (the last line runs into the first; the last frame equals frame 0).
- Test the dark midnight look against cream paper.

## House rules v2 (this series; supersedes the hook rules in `../chasing_pi/SERIES_PLAN.md`)
**Before scripting**
- Write the payoff frame and the last line first, then the frame-0 question they answer.
- One main question with 2–3 candidate answers; aim for a viewer who is about 50% sure.

**First 8 seconds**
- Frame 0: something already moving and unresolved, Pip's face, no title, logo or greeting.
- Voice from 0.00 s. It adds stakes and never reads the on-screen text aloud.
- On-screen text: the question in 8 words or fewer plus the candidates, inside the safe zone. Never the answer.
- Foreshadow at 3–8 s: what the viewer will be able to do by the end ("from the equations alone"), without the answer.
- No "Previously…" before 8 s. A callback, if any, is 1–2 s inside the setup or goes in the post caption.

**Middle**
- Join lines with "but" or "so", never "and then".
- Re-hooks about every 10–15 s (a mini-loop that closes on a "but"). At most two loops open at once; every loop closes.
- A visual event every 2–4 s; no still frame of 2.5 s or more (the freeze gate).
- One escalation: a bigger matrix, a zoom or slide, or a second machine.
- A visible progress cue during the build (dots).
- The viewer's turn is a prediction before the payoff: "Lock in your guess", with 3-2-1 over moving animation.
- The words "comment", "follow" and "share" appear in neither voice nor on-screen text.

**Ending**
- The payoff lands in the last fifth (about 50–58 s of 64 s), on the frame-0 composition.
- After the payoff: one twist line and a "NEXT: …" chip, 6 s or less. Hard stop. No recap.
- The last frame matches frame 0 compositionally (the sheet, the lines or the machine, Pip, the headline rows).

**Kept from the old rules** (the research supports them): moving frame 0, voice from frame 1, Pip's face, burned-in word
captions, text-safe zones (top 10%, bottom 25%, left 5%, right 14%), full-bleed paper, freeze gate, at least 61 s by
ffprobe, true peak ≤ −1 dBFS, one ElevenLabs take per episode.

**Post caption:** one genuine content question (which pair would you have bet on?), never a demand to comment, tag or
share. Keep the "N/7" tag; add the episode to a Series if the account has it; keep it public at least 7 days.

**Measure one variable per episode.** Log 3-second views ÷ views (hook), 1-minute views ÷ 3-second views
(completion), minutes viewed ÷ views, where the retention graph drops, shares, follows and qualified views.

## Production notes
- Kit: `gridkit.py` (imports `../odds_that_lie/oddskit.py` for Pip, captions and the Facebook gates).
  `Panel` is a sheet of graph paper that pans (`cam`) and warps (`L`), with lines clipped to it; `GridScene` captions
  every line (the hook line too, since its words are not the headline's); `GRID_STILLS=t1,t2,… manim …` renders one
  frame per listed time for layout checks (seconds instead of minutes).
- Voice: `python3 tools/el_narration.py projects/grid_machine/<ep> --voice FSZ4QLofSALZxepAyq63 --speed 1.03 --stability 0.4 --style 0.3`
  (dry run first). This voice reads slowly with long pauses; `python3 tools/tighten_vo.py projects/grid_machine/<ep> --cap 0.36 --long 0.6 --long-before Zero. One.`
  shortens silences inside lines in the edit (the raw take stays in `audio/raw/`; no new characters).
- Finish: `cd projects/grid_machine/<ep> && python3 ../../chasing_pi/finalize.py . <master.mp4> grid_machine_epN_v1_1080x1920_60fps --cover T`.
- Text-only proof: `FB_TEXT_ONLY=1` render, then `tools/safe_zone_check.py <video> --bg-image <paper_bg.png> --fps 10 --list`.
- Formulas: key equations on one line at full size (`fit(btex(...))`); never a two-line headline with `\frac`.
