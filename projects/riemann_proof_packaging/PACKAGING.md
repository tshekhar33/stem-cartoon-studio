# Packaging: the Riemann proof film (`rp_master_v1_1080p.mp4`, 5:17), 9 Dec 2026

**Update (9 Dec): v2 thumbnails** are drawn in the owner's own thumbnail hand (Anton headlines, the kit's Nu, dashed
yellow circle). See `STYLE-NOTES.md`. Use the v2 files: `cover_P1_solved_v2`, `cover_P2_17_million_lines_v2`,
`cover_P3_why_this_line_v2`. P2's headline is now **17,000,000 LINES = 1 SENTENCE** and P3's is **WHY THIS LINE?**.

The owner's film was built on branch `claude/project-thread-ms1gg5` in `projects/riemann_proof/`. This folder only reads
from it and changes nothing there. Thumbnails: `renders/riemann_proof_packaging/`; drawn by `covers_rp.py` in the
film's own dark style.

## 1. The film, understood

**What it is:** a 5:17 visual explainer told around the news.

**The hook (0:00–0:36):**
- 0:00 "Is the Riemann hypothesis solved? A machine says yes." The first frame is THE RIEMANN HYPOTHESIS, a gold
  SOLVED? stamp, and a terminal: `> check proof`, then YES ✓.
- 0:05–0:18 20 Nov 2026, Levent Alpöge's four-page note, and the quote "…working with Claude, discovered a proof…".
- 0:19–0:25 17,000,000 lines of code, and Lean ticking every step.
- 0:27–0:36 "What it proves fits in one sentence": every zero of ζ sits on the line Re(s) = ½. Dots on a line, their
  waves, a prime staircase. Then the question that carries the film: "So why would dots on a line decide where the
  prime numbers fall?"

**The body:** the question is answered visually, in order.

| Time | Chapter | The picture |
|---|---|---|
| 0:36 | Primes look random | the grid, gaps, the staircase; Gauss's curve tested at a million (78,628 against 78,498) |
| 1:08 | Riemann's waves | his curve misses by only 29; one wave, then 100, rebuild the staircase: one zero, one wave |
| 1:41 | What is a zero? | a spinning chain of arrows lands back on its start at 14.13, 21, 25; 12 trillion checked |
| 2:15 | One zero off the line | a mirror pair pulled off the line: one wave grows louder and drowns the pattern |
| 2:45 | The ceiling, now proved | √x · ln x / 8π against the real miss: 550 against 130; PROVED |
| 3:06 | The prime race | primes below a million by last digit: four lanes, nearly even |
| 3:36 | How do you check a proof this big? | the paper tower; Lean's steps; "trust me" refused; 21 Nov "full confidence"; 17M → 76k lines |
| 4:14 | Does anyone understand it? | belief before = belief after; THE ORDER OF THINGS: a certificate before understanding; PEER REVIEW: PENDING |
| 4:46 | The $1,000,000 question | Clay's three conditions; end screen: "watch that one next" (our earlier video) |

**The idea in one line:** the hardest problem in maths has a machine-checked yes, and here is what it actually says,
seen as dots on one line deciding where every prime falls.

**The style:** the channel's dark style with Nu.
- Near-black ground; teal zeros on the critical line; gold primes and stamps; green checks; serif quotes; mono code.
- Our earlier video on this news, "Riemann Hypothesis Proof by Claude? Here's the Catch", is the channel's best
  recent performer: 2.8K views in two weeks, about three times the uploads around it (360 to 1,300). Its thumbnail used this same look.

## 2. The competition, by family

The news broke on 20 Nov 2026. By 9 Dec it is past its peak but still live:
- The Rest Is Science (3 Dec) is still at about 3,600 views an hour.
- A 54-second Short on "no one understands it", on a 3.6K-subscriber channel, made 282K views in three days.

| Family | Outliers (views) | How they draw it |
|---|---|---|
| **News: the problem's name plus a verdict** | Numberphile "The Riemann Hypothesis Falls (reaction)" 1.55M; "How did they crack the Riemann Hypothesis?" 2.06M; "No-one was close…" 2.47M; doktor z tiktoka (Polish) 1.62M on 230K subs; Bebar Bilim (Turkish) 2.32M; Evrim Ağacı (Turkish) 1.47M | RIEMANN HYPOTHESIS in giant heavy type, then one verdict word: FALLS?, HOW?, "AI SOLVED". Black or plain ground, white and yellow or red. Often a face (Alpöge, the presenter) |
| **Machine: the monster number and the check** | Fireship "17 million lines of AI slop just cracked a 167-year-old math problem…" 2.72M; Hank Green "AI is Proving Things No One Understands*" 3.02M; Juliandailys "AI Cracked the Riemann Hypothesis? No One Understands It" 282K on 3.6K subs; our own "…Here's the Catch" (2.8K, about 3× our recent uploads) | the 17 million lines in the title; code, a check, and incomprehension ("Nobody explained it.", "That world is gone") |
| **Explainer: the object and one question** | Quanta "The Riemann Hypothesis, Explained" 8.52M (its description updated for 20 Nov); 3Blue1Brown "But what is the Riemann hypothesis?" 6.37M; 3Blue1Brown "What if AI solved the Riemann Hypothesis?" 3.96M | ζ(s), the zeta spiral, primes as coloured discs; black ground, one glowing curve; in 3Blue1Brown's grammar, a red "Why?" and an arrow |

**Title patterns that won this month:**
- the big number: "17 million lines…", "167-year-old", "41 days";
- a question with a verdict: "Falls?", "How did they crack…?", "AI Cracked…? No One Understands It";
- "what does it mean": "Riemann Is Proven. What Does That Mean For Math…".

**Where our film fits:** of the three, it is the one that explains what the proof proves, in pictures, in five
minutes. The news reactions run 13 to 45 minutes and the explainers predate the proof.

## 3. Three packagings

Each pairs a title and a thumbnail. Each thumbnail is drawn from the film's own pictures, so the click is confirmed
in the first seconds.

### P1 — "SOLVED?" (news family; launch package)
- **Title:** **Is the Riemann Hypothesis Solved? A Machine Says Yes**. These are the film's first two sentences,
  word for word.
- **Thumbnail:** `cover_P1_solved_1280x720.jpg`. It is the film's first frame, enlarged:
  - THE RIEMANN HYPOTHESIS in giant white;
  - the gold SOLVED? stamp;
  - the terminal: `> check proof`, then YES ✓;
  - the line of zeros glowing at the edge.
- **Why it works:** it is the news family's grammar (the name plus a verdict), and it answers the question people
  are typing into search. Viewers see the same picture in the first second of the film.

### P2 — "17,000,000 LINES" (machine family)
- **Title:** **17 Million Lines Proved the Riemann Hypothesis. What Did They Prove?**
- **Thumbnail:** `cover_P2_17_million_lines_1280x720.jpg`:
  - the film's paper tower of the proof, running off the top of the frame, with Nu tiny at its foot;
  - 17,000,000 LINES in gold and white;
  - one glowing green check, over a faint wall of Lean.
- **Why it works:**
  - The big number is this month's strongest title hook (Fireship 2.72M).
  - The check carries our own best-performing look.
  - The title's question ("What did they prove?") is exactly what the film answers at 0:27.
  - The film pays the thumbnail off at 0:19 (17,000,000, Lean ticks) and 3:39 (the tower).

### P3 — "Why?" (explainer family; evergreen)
- **Title:** **Why Dots on One Line Decide Where Every Prime Falls**. This is the film's own central question, from
  0:33.
- **Thumbnail:** `cover_P3_why_1280x720.jpg`:
  - the critical line with its glowing zeros and ½;
  - each zero sending out a wave;
  - the gold prime staircase, with 2, 3, 5, 7, 11, 13, 17 …;
  - a red serif "Why?" with a red arrow onto a zero.
- **Why it works:** it is 3Blue1Brown's and Quanta's grammar (the object and one question), which keeps earning
  views after the news fades. The film shows the same picture at 0:27–0:36, and again at 1:27 (waves added: 100).

Side-by-side comparisons with the outliers are made for review only, in the scratchpad (third-party thumbnails are
not stored in the repository).

## 4. How to launch and test

1. **Launch with P1's title.** Put the three thumbnails P1, P2 and P3 in Test & Compare.
   - The title matches the search ("is the Riemann hypothesis solved") and all three pictures.
   - Let it run until YouTube reports (3 to 14 days, at least about 3,000 impressions per variant).
2. **Then test the title** with the winning thumbnail, using P2's or P3's title.
   - Use Studio's title test if it is offered; otherwise switch manually for 7 days each and compare.
   - Expect P2's title to win while the news is warm, and P3's once it has cooled (from late December). Plan a
     switch to P3 in January either way.
3. **Point traffic at it:**
   - End screen: the film says "Watch that one next. It's right here." Set that element to "Riemann Hypothesis Proof
     by Claude? Here's the Catch".
   - Add the reverse link: an end screen or card from that video to this one, which is the deeper sequel.
   - Pinned comment: see below.
   - Community post: "The Riemann hypothesis has a machine-checked proof. Can you say in one sentence what it
     proves? (The film does it at 0:27.)"

## 5. Upload sheet

**Description (paste as is; works under any of the three titles):**
```
On 20 November 2026 a mathematician posted a four-page note: working with Claude, he had found a proof of the Riemann hypothesis. Attached were 17 million lines of Lean, and Lean accepted every step. What it proves fits in one sentence: every zero of the zeta function sits on one line. So why would dots on a line decide where the prime numbers fall?

0:00 Is it solved? A machine says yes
0:36 Primes look random
1:08 Riemann's waves
1:41 What is a zero?
2:15 One zero off the line
2:45 The ceiling, now proved
3:06 The prime race
3:36 How do you check a proof this big?
4:14 Does anyone understand it?
4:46 The $1,000,000 question

The numbers: Gauss's curve predicts 78,628 primes below a million; there are 78,498. Riemann's version misses by 29. The first zeros sit at heights 14.13, 21.02, 25.01; by 2021 more than 12 trillion had been checked, all on the line.

Earlier: Riemann Hypothesis Proof by Claude? Here's the Catch: [link]

#mathematics #riemannhypothesis #primes
```
- **Pinned comment:** "Before 0:36: why would dots on one line decide where the primes fall? Guess, then watch."
- **Tags:** riemann hypothesis, riemann hypothesis solved, riemann hypothesis proof, claude riemann, lean proof,
  17 million lines, zeta function zeros, critical line, prime numbers, prime number theorem, millennium prize, levent
  alpöge, neutron and numbers.
- **Captions:** `projects/riemann_proof/packaging/rp_captions_en.srt` on that branch (84 cues).

## 6. Fact flag before upload

The film's own README on that branch marks **The Atlantic quote at 4:45** ("No human, not even Alpöge, understands
the proof today") as **not confirmed by search**. None of the three packagings, nor the description, rests on it.

Before upload, either confirm the quote with its link or replace it, for example with "No human-written account has
been peer-reviewed yet". That sentence is already in the voice-over and is enough. A misattributed quote on a news
topic invites a correction comment that gets pinned against us.
