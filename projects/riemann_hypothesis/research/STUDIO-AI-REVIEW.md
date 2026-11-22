# Review of YouTube Studio's AI answers (22 Nov 2026)

The owner ran the pre-filled Studio prompts from `RESEARCH-DOSSIER.md` and chose: title "The $1M Riemann Trap: Solved at
Last?", the "17M LINES OF PROOF" thumbnail with the 1914–2026 bar, hook version 2 ("The 17-Million-Line Catch") and its
outline.

## Decision: Studio's script is used word for word

`script_source.py` is Studio's voice-over, all of it, unchanged; a check compares it word by word with the pasted text
(`studio_voiceover.txt`): identical. Two numbers are spelled out in the recording script only, so the voice reads them
one way: `14.13i` as "fourteen point one three i" and `0.75` as "zero point seven five".

## Studio's own numbers are off

- **Length.** Studio says 535 words and 4:45. The voice-over is **383 words**. At this voice's 144 words a minute that
  is about 2:40 of speech, so the film runs about **2:55** with the end screen (planned: 2:33 of voice). Studio's per-beat timestamps will not
  hold; the film follows the recording.
- **Pace.** Studio's "115–120 words a minute" is not what the voice does.

## What changes off the voice-over (times are Studio's beat labels)

- **Cover A**: the AI image's code was gibberish; it now shows Mathlib's statement of RH and the reported axiom check.
  The green bar means something true: filled to two thirds (proved on the line by Aug 2026), dashed to the 2026 dot
  (all of them, claimed). "17M" rounds 17.4 million down.
- **0:05 "Anthropic and Lean badges"**: names as plain text, no logos (no implied endorsement).
- **0:20 "Clay Institute document marked STILL UNSOLVED – 2 YEAR WAIT"**: no imitation of a Clay document. Our own
  status board: "Clay: unsolved (22 Nov 2026)". "2 year wait" is not the rule (two years after refereed publication and
  general acceptance), so the board says "publication, acceptance, then two years".
- **0:25 "critical line flickering with question marks"**: kept; the zeros are drawn at their true heights.
- **0:50 red envelope**: drawn as the real RH bound √x ln x / 8π, which the true count stays inside (checked at 10⁴, 10⁵,
  10⁶).
- **1:55 "3D landscape, valley dips"**: our own picture of |ζ| along the strip, valleys at the real zeros.
- **2:20 "100 waves rebuild the staircase"**: computed from the first 100 real zeros (`research/test_staircase.png`).
- **2:45 "rogue dot placed at x = 0.75"**: labelled Re(s) = 0.75 (a dot in the plane, not an x value); its wave is drawn
  growing like x^0.75 against √x.
- **3:35 counter**: "10 trillion zeros checked" (Clay's figure).
- **4:30 twin primes**: (11, 13) and (1,000,037, 1,000,039), both checked prime pairs.

## Lines to query (the owner decides; none is changed; times are planned)

**Wrong or misleading as spoken** (`tools/verify_math.py` prints these as NOTE lines):

| Line | Issue | Smallest fix, if wanted |
|---|---|---|
| "…announced a claimed proof." (0:04) | The hook never says *of what*: the Riemann Hypothesis is first named at about 0:40. Viewers arriving from search hear 25 s without the topic. `hook_lint.py` FAILs A2. | "…announced a claimed proof **of the Riemann Hypothesis**." |
| "…rebuilds before your eyes—provided every zero sits in one exact place." (1:17) | The zeros rebuild the staircase wherever they sit: Riemann's formula is an identity. Where a zero sits sets how loud its wave is (the next sentence's point). | "…rebuilds before your eyes—**and where each zero sits sets how loud its wave is**." |
| "The Lean check means the syntax contains no logical flaws." (2:11) | Lean checks every logical step from the axioms, not the syntax (a syntax check only reads the code). | "syntax" → "**logic**" |
| "The Clay prize requires two full years of publication" (2:16) | The rule: refereed publication, general acceptance, then two years. | "two full years **after** publication" |

**Loose or time-sensitive** (true enough, but worth a look):

| Line | Issue | Smallest fix, if wanted |
|---|---|---|
| "But this 112-year timeline holds a hidden catch." (0:14) | 112 years counts from Hardy's 1914 result (the thumbnail's bar); the problem itself is 167 years old (1859). Viewers may hear it as the problem's age. | keep, or "this 167-year **problem** holds a hidden catch" |
| "…or will it remain unsolved?" (0:21) | If the Lean proof is correct, the problem is solved whether or not anyone understands it. | "…or will it stay a **black box**?" |
| "…fully checked by computer." (0:10) | Accurate for the Lean kernel; some independent end-to-end comparator runs were still in progress on 22 Nov. | delete "fully" |
| "…a note far too loud that shatters prime distribution." (1:33) | The prime number theorem would still hold; the error bound would fail. | "…that **breaks the bound**" |
| "…no human has explained what Claude's code actually did." (2:17) | Time-sensitive: human expositions are being written. Re-check on upload day. | "…no human has **fully** explained…" |
| "If machine verification can conquer…" (2:25) | Verification checks a proof; finding it was the AI's and Alpöge's work. | "If **machines** can conquer…" |

## Gates on the planned timing (Studio's text)

- `hook_lint.py`: **FAIL** A2 (no above-floor object by 0:30; the tool's word list lacks "Riemann", but the point stands:
  the hook never names the problem), **FAIL** B1 (a false positive: it counts the date "20 November 2026" as
  arithmetic), WARN A1, A3.
- `structure_lint.py`: **WARN** S3 (151 words a minute planned; this voice preset read the last film at 144). PASS S1,
  S2 (question at 0:21), S4 (10 pauses), S7 (handoff at 2:25).
- `tools/verify_math.py`: 23 / 23 computed checks pass; 7 sourced facts; 7 NOTE lines (above).
- Title (`title_lint.py`): WARN, 37 characters (under 40); no words repeated with either cover.

## Re-check on upload day

Clay's status page, the Lean community statement (any update to the comparator runs), and any human-readable exposition
of the proof. Update the pinned comment, and the "not yet accepted" and "no human has explained" lines if they change
before recording.

## After the recording (22 Nov 2026)

The owner recorded Studio's text as written with a new voice, **Dan ("Upbeat Dynamic and Friendly")**, 2:37. Every
queried line is in the recording unchanged (checked by recognition on those windows), so the film follows Studio's
words and the screen carries the true relations. Dan reads "20 November 2026" as "November twentieth, twenty
twenty-six" (the aligner maps it).

The owner asked for the audio to run at least 3:10, with pauses and a music bed:
- `tools/insert_pauses.py` now stretches to a target: 3.2 s music interludes where each chapter starts, payoff and mid
  pauses at 1.8 s and 1.3 s, ordinary gaps about 0.8 s, the hook kept tight (0.45 s); 33 edits, 23.1 s added; the
  narration ends at 3:00 and the film, with its 15 s end screen, runs **3:15**.
- `tools/make_audio.py` adds a synthesised music bed (96 BPM; pad, plucked arpeggio, sub bass; a soft kick and shaker
  from chapter 1; a riser into each interlude and a soft hit on each chapter's first word; resolving over the end
  screen), ducked about 11 dB under the voice.

Measured gates: structure **PASS** (129 words a minute, 10 pauses of 0.8 s or more, question at 0:22, handoff at
2:50); hook **FAIL** A2 (the problem is first named at 0:49) and **FAIL** B1 (the date, a false positive), WARN A1,
A3. Loudness −13.7 LUFS, −3.9 dBTP (gate −15 to −13, at or below −1).
