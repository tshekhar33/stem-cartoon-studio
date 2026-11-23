# Review of YouTube Studio's voice-over (24 Nov 2026)

The owner ran prompt 3 (hook) and prompt 4 (outline and full voice-over) from `PACKAGING.md` section 11 for the
package "The Visual Proof That Makes Inverse Trig Obvious" / "TRIG IN REVERSE", and chose hook version 1.

## Decision: Studio's voice-over is used word for word

`script_source.py` is Studio's text, all of it. Only the notation changes: Studio wrote LaTeX ($\pi/6$,
$-90^\circ$, $\sin^{-1}(0.5)$ …), which the script writes as it reads on screen (π/6, −90°, sin⁻¹(0.5) …).
`tools/check_script.py` compares the script with the pasted text (`studio_voiceover.txt`): identical, token for token.
The recording script spells every piece of maths the way the voice should say it (`SPELL` in `script_source.py`).

## Studio's own numbers are off

- **Length.** Studio says 661 words. The voice-over is **530 words** (it was the same with the Riemann script: 535
  claimed, 383 real).
- **Planned timing.** With the maths spelled out, the planner gives 3:51 of voice and 4:06 with the end screen. After
  the recording, the pause edit can stretch it to about 4:30, as for the last two films.

## My own error, which Studio fixed

My prompt 4 said "near the top the circle turns almost vertical". That is wrong: the circle is vertical at height 0
and flat near the top, which is why the arc grows faster and faster there. Studio's line has the geometry right
("Near height zero, the circle is nearly vertical … Near the peak, … flattens horizontally"), but it uses the word
"curvature" (below). The prompt and the dossier are corrected.

## Lines to query (the owner decides; none is changed)

**Worth fixing before recording** (`tools/verify_math.py` prints these as NOTE lines):

| Line | Issue | Smallest fix |
|---|---|---|
| h6 "But what breaks the geometry the moment that height exceeds one?" | The film never answers it, and p1 later calls π "our opening riddle". A question promised and never answered costs trust at the end. | "But how can one glowing arc secretly calculate π?" (it matches p2: "Remember how this geometry secretly calculates π?") |
| a1 "…the angle in radians is literally the arc length." | "literally" is on the banned list (`CHANNEL_GROWTH_PLAYBOOK.md` section 6). | delete "literally" |
| s4 "Near the peak, the curvature flattens horizontally…" | A circle's curvature never changes; what flattens is its direction. | "Near the peak, the circle flattens out…" |
| p5 "This discovery belongs to Madhava of Kerala…" | Overstated: none of Madhava's own texts survive; later Kerala texts credit him. | "This discovery is credited to Madhava of Kerala…" |

**Loose but fine** (the screen carries the precise version):

| Line | Issue | What the screen shows |
|---|---|---|
| p4 "Expanding this curve yields 1 − 1/3 + 1/5 − 1/7…" | It is the area that gives the series: 1/(1 + x²) = 1 − x² + x⁴ − …, and the areas from 0 to 1 are 1, 1/3, 1/5 … | the strips of each term adding up |
| p6 "…summing 1,000 terms yields 3.1406." | 1,000 terms sum to 0.7851 (π/4); four times that is 3.1406. | "× 4 = 3.1406" |
| a3 "…1/sin(0.5) is 2.086…" | True in radians (in degrees it is 114.6). | "(0.5 in radians)" |

If the owner adopts the four fixes, tell Claude: `script_source.py`, the recording script and the checks are rebuilt
from the changed text.

## Gates on the planned timing

- `tools/check_script.py`: **PASS**, 530 words, token for token.
- `tools/verify_math.py`: **24 / 24** computed checks pass; 2 sourced facts; 7 NOTE lines (above).
- `tools/check_elevenlabs.py`: **PASS**, 7 blocks, all under 3,000 characters.
- `hook_lint.py`: **WARN**.
  - PASS: A1, A2 ("sine" at 0:00) and B1.
  - WARN A3: no "by the end" promise. The promise is there in h5 at 0:20 ("This single picture reveals why …"), so it
    passes by hand.
- `structure_lint.py`: **FAIL** on S3 only.
  - S3: 176 words a minute as planned, counting the spelled-out maths; the target is 130–140. The pause edit after
    recording fixes this, as for the last two films.
  - PASS: S2 (question at 0:30), S7 (handoff "Why?").
  - WARN: S1, S4 (6 planned pauses; the edit adds the payoff silences).
