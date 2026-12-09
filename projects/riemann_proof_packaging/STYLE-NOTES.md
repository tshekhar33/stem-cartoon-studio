# The dark style and the owner's thumbnail hand: what I learned (9 Dec 2026)

Sources, all read only, nothing changed there:
- The dark-style kit: `projects/style_kit/src/kit.py` on branch `claude/project-thread-qokpvj`.
- The films in that style:
  - `riemann_proof` on `claude/project-thread-ms1gg5`;
  - `koch_snowflake`, `one_operator`, `power_rule_4d` and `stair_calculus` on `claude/project-thread-e09epe`.
- The owner's own thumbnail images in those projects' `plan/` folders.
- The channel's published thumbnails (vidIQ, 9 Dec).

## The film style (dark kit)

**Palette** (kit tokens). Colour always means one thing per film.

| Token | Hex | Use |
|---|---|---|
| BG | `#08080B` | near black |
| CHALK | `#ECE8DF` | structure and characters |
| DIM | `#7E888E` | context |
| TEAL | `#4DB6C6` | the quantity followed |
| GOLD | `#E9B949` | gains, light, primes |
| COPPER | `#C9683E` | losses |
| GREEN | `#3FCCA4` | checked |
| PINK | `#EC6A86` | danger or error |
| PAPER | `#E9DFC8` | paper |

The Riemann film adds CYAN for zeros and their waves, VIOLET for Riemann's curve and CORAL for a miss.

**Type**
- Gaegu: hand-written mono-line, for labels and maths.
- Cormorant Garamond italic: the documentary layer (quotes, lower thirds).
- Montserrat Black or Bold: the hook's title lettering, and tracked small caps (LINES OF CODE, PYTHON, CALCULATOR).
- DejaVu Sans Mono: code walls.

**Nu, the host**
- A chalk ring head with a tilted teal orbit and a bright neutron dot (the channel's signature).
- Two dot eyes carry the emotion: neutral, wide, up, happy, flat, sad.
- Thin mono-line limbs on a joint rig; the back limbs at 62 % opacity.
- 13 poses, kept as data: stand, lean_in, think, point, cheer, shrug, shock, slump, present, walk, sit, defeated.
- The foil, **Shade**, is a tall dark silhouette with a rim light and two amber eye slits ("the system", "the
  intuition that fools you").

**Set and props**
- A dark stage floor, one overhead light cone with a pool of light, and floating dust.
- Props: coins, value blocks, a hanging chalk slate holding the rule of the game.
- The documentary layer: an archival card, a typeset document with a highlighter, a serif quote and a lower third.

**Rules the owner set across these films**
- One anchor formula and at most three rows.
- No boxes or chips; nothing overlapping.
- The hook shows only what the voice says.
- Soft sound effects, on meaningful events only.
- Long form must breathe. Owner feedback on the Riemann proof v1: "pacing too fast… animations too abrupt". v2
  answered with natural pauses: sentence 0.62 s, question 0.80 s, paragraph 1.40 s, "aha" 1.2–1.8 s. Short moves
  stretch up to 1.6×, chapter changes fade over at least 0.6 s, and a soft pad bed ducks under the voice.
- **The hook opens on the thumbnail.** one_operator's 1080p hook was rebuilt to open on the owner's yellow "2-BUTTON
  CALCULATOR" thumbnail. The Riemann film opens on THE RIEMANN HYPOTHESIS, SOLVED? and YES ✓: its own best
  thumbnail.

## The owner's thumbnail hand

What the owner made or approved for these films (one_operator ×2, power_rule_4d ×2, u_sub) and published (0⁰
"WHICH IS IT?", the determinant "IT FLIPS INSIDE OUT", "TRIG IN REVERSE", the Riemann "Nobody explained it."):

1. **A headline in Anton** (heavy and condensed), white, with the key line in yellow. It is two to four words, often:
   - an equation: "4 PIECES = 1/4";
   - a question: "WHERE IS DU?", "WHICH IS IT?";
   - a claim: "2-BUTTON CALCULATOR", "IT FLIPS INSIDE OUT".

   It has a dark drop shadow, and sometimes a yellow box behind one word.
2. **One neon hero object**: a cyan tesseract with a gold piece, green areas, a neon parallelogram, a glowing
   yellow "?". It sits on black, a dark blueprint grid or a chalkboard. Bright yellow grounds are used only for the
   AI-photo style.
3. **A dashed yellow circle** on the spot that matters (the tesseract's corner), and a curved arrow to it.
4. **Labelled devices that disagree**: a terminal "PYTHON" says 1, a "CALCULATOR" says Math ERROR.
5. **Nu or Pip at the edge, reacting**: thinking, pointing, "!".
6. **Maths in serif** (LaTeX), labels hand-written.
7. **Two other modes the owner also uses**:
   - AI-photo thumbnails (a face with a tablet, a magnifier on a snowflake) with heavy cream or yellow italic type;
   - a single photoreal 3D object (the chain rule's metal gears, the glass integral of the 247K breakout).

## What changed in the Riemann packagings (v1 → v2)

| | v1 | v2, in the owner's hand |
|---|---|---|
| Type | Inter Black | Anton headlines (white and yellow), Montserrat Black for the film's own title lettering, Gaegu labels |
| Nu | a plain stick figure | the kit's rig: ring head, tilted teal orbit, neutron dot, dot eyes, dim back limbs |
| P2 headline | 17,000,000 / LINES | **17,000,000 LINES = 1 SENTENCE**: the owner's equation form, and the hook's own line ("…17 million lines … what it proves fits in one sentence") |
| P3 question | 3Blue1Brown's red serif "Why?" | **WHY THIS LINE?** in Anton (white, then yellow); a dashed yellow circle on a zero; the owner's yellow curved arrow; Nu thinking |
| Palette | approximations | the kit's tokens |

Files: `covers_rp_v2.py` writes `renders/riemann_proof_packaging/cover_P*_v2_*`. The v1 files are kept.
