# Research dossier: the Riemann Hypothesis film (22 Nov 2026)

The owner wants the next long video on the Riemann Hypothesis (RH). Inputs: a ChatGPT research PDF ("Rebuilding a Riemann
Hypothesis Video Without Copying the Reference", 20 pages) and the reference video it discusses. This file checks the
PDF against sources, analyses the reference, adds what the PDF missed, computes the maths the pictures need, and
recommends an angle. **Nothing here is a script**: the script comes from the owner's Studio chain (prompts below), as
usual, and is used word for word.

**Disclosure.** This dossier was written by Claude, made by Anthropic. The claimed proof is by an Anthropic mathematician
working with Claude. I have kept to sourced, dated facts, quoted the sceptical voices, and marked every point I could
not read first-hand. Please read the key sources yourself before upload.

## 1. Where the story stands (as of 22 Nov 2026; re-check on upload day)

| Date | Event | Confidence |
|---|---|---|
| 1859 | Riemann's paper; the hypothesis: every nontrivial zero of ζ has real part ½ | textbook |
| 13–19 Aug 2026 | Alpöge and Furman, arXiv:2608.13637: unconditionally, at least two thirds of the nontrivial zeros are simple and on the critical line (0.6725 with the Montgomery–Taylor window); the proof was produced by an internal Claude research model and checked by the two authors. Previous record about 41.7 % (5/12). A partial theorem, not RH. | arXiv abstract (via search) |
| 20 Nov 2026 | Levent Alpöge (Anthropic) posts a four-page note claiming a proof of RH and the Generalized RH found "working with Claude", with a Lean 4 library of about 17.4 million lines (175,187 files). No human-readable proof; Quanta reports his attempts to get a readable text ran past 250,000 pages. | Quanta, SciAm, Nature, GitHub mirrors |
| 20 Nov 2026 | Hours later Ravi Vakil (AMS president) posts a "hurried announcement" of a 940-page all-human proof of GRH by Alessandro Masullo (Stanford). About eight hours later Vakil adds that several people reported problems, found with help from AI models; independent audits say the manuscript does not prove GRH as written. Not accepted. | Vakil's blog (via search), SciAm, audits |
| 21 Nov 2026 | Joint statement of the Lean and Mathlib communities, endorsed by the Lean FRO and the Mathlib Initiative: full confidence that the statement and proof are correct. The statement checked is Mathlib's own `RiemannHypothesis`, matched to Alpöge's theorem by two independent tools (comparator, con-leche); only the three standard axioms. The statement certifies RH; GRH is claimed in Alpöge's note but not in the certified statement. MIT's Andrew Sutherland compiled it independently; some end-to-end comparator runs were still listed as in progress on 22 Nov. | Lean statement and GitHub repo (via search), SciAm |
| 22 Nov 2026 | Clay Mathematics Institute: RH still listed as unsolved; its page says the first 10 trillion zeros have been checked. Clay's rules require publication in a qualifying refereed outlet, general acceptance, and at least two years. | secondary sources agree; claymath.org blocked from this container |

**Reactions (Nature, SciAm, Quanta):** James Maynard expects the proof to hold up; Andrew Granville called the released
note "garbled"; Tristan Buckmaster says digesting it will take a long time; Sutherland: the chance anything is fishy is
"approximately zero". The open question is understanding, not logic: nobody can yet say *why* the proof works.

**Safe wording for the film:**
- Yes: "a claimed proof", "checked line by line by the Lean proof checker", "the Lean community says it has full
  confidence", "not yet accepted by the Clay Institute", "nobody has yet explained it in words".
- No: "AI solved the Riemann Hypothesis" (as fact), "the $1 million is won", "RH tells us where every prime is", "67 %
  of RH was proved in August", "250,000 pages of Lean" (that was the readable-text attempt; the Lean is 17 million lines).

## 2. Checking the ChatGPT research PDF

**Right:** the reference's runtime (6:27) and format (talking head, black-background spiral inserts in the first
30 s); 17 million lines of Lean; the Lean/Mathlib statement; Clay's 10-trillion figure, "Unsolved" and prize rules; the
August two-thirds result and its 0.6725 constant; the order *primes → error → zeta → zeros → ½ → proof question*; "RH
bounds the error, it does not predict each prime"; "numerical checks are evidence, not proof"; the off-line dot as the
picture of a counterexample; primes as a song and zeros as its frequencies (true: see section 5).

**Wrong or missing:**
1. **It could not identify the reference.** It is Dr. Trefor Bazett, "Biggest problem in math SOLVED: Riemann
   Hypothesis" (21 Nov 2026, 6:27, about 111k views in a day).
2. **It misses the second proof of the same day** (Vakil/Masullo, 940 pages, problems found within hours). The reference
   video is built on exactly that contrast: one proof a machine has checked but nobody understands, one a human wrote but
   nobody has checked.
3. **It misses that the news slot is already taken.** 3Blue1Brown posted 13:39 on 22 Nov (1.46M views in under a day);
   SciencePetr "Did AI Just Prove The Riemann Hypothesis?" (427k); a dozen smaller channels. Its first title choice, "Did
   AI Just Solve Math's Biggest Mystery?", would sit beside SciencePetr's near-identical title. A channel of our size
   cannot win the news race; it can win the explainer search (section 4).
4. **"Two days ago" ages badly**: our film ships days later. Use the date ("On 20 November 2026…").
5. **Length.** It proposes 10:15–10:45 (about 1,400 words). The channel's average view duration has been 1:10–2:10
   whatever the length, and this voice reads 144 words a minute. Recommended: about 600 words (about 4:45), see section 6.
6. **Tools.** After Effects, Desmos and Manim do not apply: our engine renders every frame from computed data.
7. **Scope.** It says the Lean statement covers RH; it does not mention that the GRH part is claimed but not in the
   certified statement.

## 3. The reference video (Dr. Trefor Bazett, 6:27)

- **Form:** presenter to camera in a home studio for almost all of it; a black-background spiral of ζ(½ + it) in the
  first 30 s, cut in and out with the face; no further maths on screen.
- **Content:** news commentary. Two proofs in one day; Lean explained in one sentence; "nobody understands it";
  Masullo's 940 pages and the holes AI found in it; the romantic era (Wiles) against the AI era; the mountain metaphor;
  Navier–Stokes earlier in the year; "what do you think?".
- **What it does well:** a strong first line (the most significant day of his career), a clear tension (machine-checked
  but not understood against human but unchecked), personal stakes.
- **What it never does:** explain what RH says, why primes care, what a zero is, why ½, or why 10 trillion checks are not a
  proof. That is the gap.
- **Its slips:** it calls the Lean proof "over 250,000 pages" (the readable-text attempt, not the Lean), and says it is
  verified to prove "a generalized version" (the certified statement is RH).
- **Not to copy:** its title wording, opening line, two-proofs-one-day framing as the spine, mountain metaphor, spiral
  insert, or ending question. The transcript was read for analysis only and is not stored in the repository.

## 4. Search and competition (vidIQ, 22 Nov)

| Keyword | Monthly searches | Competition (0–100) | Note |
|---|---|---|---|
| riemann hypothesis | about 193,500 | 78 | +2,178 % this month; top markets India 16 %, US 11 %, Pakistan 7 % |
| riemann hypothesis explained | about 21,000 | **42** | the best target: high intent, lower competition |
| what is the riemann hypothesis | about 8,800 | 65 | |
| bernhard riemann | about 5,000 | 31 | |
| ai mathematics | about 15,000 | 50 | |

Evergreen leaders still rank: Quanta "The Riemann Hypothesis, Explained" (2021), 3Blue1Brown's zeta video (2016),
Numberphile (2014). None can show the 2026 status.

## 5. The maths behind the pictures (computed: `compute_rh.py`, `rh_numbers.json`)

- The first zeros: ½ + 14.1347i, ½ + 21.0220i, ½ + 25.0109i, ½ + 30.4249i, ½ + 32.9351i… (the first 100 all on the line).
- ζ(2) = π²/6 = 1.6449…; Euler's product over the first 1,000 primes gives 1.6449; ζ(−2) = ζ(−4) = ζ(−6) = 0.
- Counting primes against the smooth guess Li(x):

| x | π(x) | Li(x) | Li − π | RH bound √x ln x / 8π |
|---|---|---|---|---|
| 1,000 | 168 | 177.6 | 9.6 | (holds from x ≥ 2,657) |
| 10,000 | 1,229 | 1,246.1 | 17.1 | 36.6 |
| 100,000 | 9,592 | 9,629.8 | 37.8 | 144.9 |
| 1,000,000 | 78,498 | 78,627.5 | 129.5 | 549.7 |

- **The signature picture** (`test_staircase.png`): Riemann's formula rebuilds the prime staircase from the zeros. The
  smooth curve alone misses every step; with 3 zeros it starts to bend; with 30 and 100 it hugs the true staircase.
  Every zero adds one wave. That is the song, and it is real data, not an illustration.
- **Why exactly ½ (the film's payoff):** a zero at β + iγ adds a wave whose size grows like x^β. On the line (β = ½)
  every wave grows like √x: about 1,000,000 at x = 10¹². One zero at β = 0.75 would add a wave of about 1,000,000,000:
  a single note a thousand times louder than all the others, enough to break the bound in the table above. That is why
  one off-line dot would matter.
- **Progress on the line, for a progress bar:** 1914 Hardy, infinitely many zeros on the line; 1942 Selberg, a positive
  fraction; 1974 Levinson, more than ⅓; 1989 Conrey, more than ⅖; 2020 Pratt–Robles–Zaharescu–Zeindler, more than 5⁄12;
  Aug 2026 Alpöge–Furman (with Claude), at least ⅔ (simple and on the line); Nov 2026, all of them: claimed, Lean-checked,
  not yet accepted.
- **Evidence is not proof:** the first 10 trillion zeros were checked (Gourdon 2004); Platt and Trudgian (2021) made the
  check rigorous up to height 3·10¹², about 12.4 trillion zeros. Infinitely many remain.

## 6. Recommendation

**Angle: "riemann hypothesis explained", with the 2026 claim as the hook and the staircase rebuilt from zeros as the
proof you can see.** Not news commentary (taken), not a history lecture (Quanta did it), not a talking head. The viewer
leaves knowing what was claimed, what was checked and what is still open, and why one dot off the line would matter.

**Spine (about 600 words, about 4:45 at this voice's 144 words a minute):** the claim and the status (who checked what)
→ primes look random, but their count follows a smooth curve with wobbles → how big can the wobbles get? → Euler: a sum
over all numbers is a product over primes → the zeros, the strip, the line at ½ → each zero is a wave; 100 of them
rebuild the primes → why ½: an off-line zero is a note too loud → 10 trillion checked is still not a proof → what the
Lean check means and what is still missing → handoff.

**Pictures that are ours:** the staircase rebuilt from real zeros, wave by wave (signature); the loudness picture (√x
against x^0.75); the progress bar from 1914 to 2026; the counter of checked zeros shrinking beside ∞; a "checked /
understood / accepted" three-light board for the status. No spiral, no portrait, no dollar bills, no chalkboard.

**Titles to test in prompt 2** (no "Why…"; distinct from the news titles):
- "Riemann Hypothesis Explained: The Line at ½" (search-first; keyword at the front)
- "100 Zeros Rebuild the Prime Numbers" (bizarre result, our signature picture; true as shown)
- "The One Dot That Would Break the Primes" (stakes)
- "A Computer Checked It. Is the Riemann Hypothesis Proved?" (status, question earned)

**Timing:** demand is up 2,178 % now; publish within about a week, and update the pinned comment as Clay or the Lean
comparator report.

**Risks:** the status can change (another check, a flaw, a Clay statement); every status line in the script must carry
its date. Conflict of interest: see the disclosure at the top.

## 7. Studio prompts, pre-filled for this film

Run them in one Studio chat, in order. The facts block keeps Studio's script inside verified numbers.

**Prompt 2 (titles and thumbnails)**
```
For my next video, "the Riemann Hypothesis explained", with the 20 November 2026 claimed proof as the hook, write 4 title and thumbnail packages. Facts to respect: Levent Alpöge (an Anthropic mathematician) claimed a proof of the Riemann Hypothesis on 20 Nov 2026, made with the AI Claude and written as about 17 million lines of the proof language Lean; on 21 Nov the Lean and Mathlib communities said they have full confidence it is correct; the Clay Institute still lists the problem as unsolved and its prize needs publication, acceptance and two years; nobody has yet explained the proof in words. The big news videos already use "Did AI just solve/prove the Riemann Hypothesis?", so do not repeat that wording. My data: titles that promise a shortcut, a secret or a bizarre result get 4-5% CTR; "Why..." titles average under 2%; 77.6% of my viewers watch on phones; my best search target is "riemann hypothesis explained". My visuals: the prime-number staircase rebuilt from the first 100 zeta zeros, the vertical line at 1/2 with one dot off it, a progress bar of zeros proved on the line from 1914 to 2026. For each package give the title (under 55 characters), the thumbnail element by element (one picture, at most 4 words, colours, what is circled), how title and thumbnail work together without repeating, the curiosity gap, and the moment in the first 20 seconds that pays it off. Rank them and name the 2 for Test & Compare.
```

**Prompt 3 (hook)**
```
For package number [K], write three versions of the first 30 seconds: the voice-over, plus what is on screen every 5 seconds. Rules: no greeting and no "this video is about"; never say the Riemann Hypothesis "has been solved" as a fact: say "claimed proof", "checked by computer", "not yet accepted"; give the date (20 November 2026), not "two days ago"; show the thumbnail's promise within 5 seconds and say it by 20; end on one question the video answers only at the end. At most 70 words.
```

**Prompt 4 (outline and voice-over)**
```
Now outline the rest of the video, about 4 minutes 45 seconds, for the highest average view duration. Keep the whole voice-over, hook included, under 600 words. Order: the claim and its status; primes look random but their count follows a smooth curve with wobbles; how big can the wobbles get; Euler's product (a sum over all whole numbers equals a product over primes); the zeros, the critical strip and the line at 1/2; each zero adds one wave, and the first 100 waves rebuild the prime staircase; why exactly 1/2 (a zero off the line would add a wave that grows like x^0.75 instead of the square root of x, a note far too loud); the first 10 trillion zeros were checked, which is still not a proof; what the Lean check means and what is still open (human understanding, Clay's acceptance); a final 15 seconds that pitches my next video as an open problem, no wrap-up. Use only these facts and numbers: pi(1,000,000) = 78,498 and the smooth estimate Li gives 78,628; the first zero is at 1/2 + 14.13i; zeta(2) = pi squared over 6; progress on the line: 1914 Hardy infinitely many, 1974 Levinson one third, 1989 Conrey two fifths, August 2026 Alpöge and Furman at least two thirds, November 2026 all (claimed). Do not say the hypothesis predicts where every prime is; say it limits how far the count can stray from the smooth estimate. 3 or 4 chapters, each harder than the last; a small payoff every 60-90 seconds; a pattern interrupt every 20-30 seconds (say what changes on screen); a bridge sentence between chapters; a climax that answers the opening question. For each beat give the timestamp, what the viewer sees, the voice-over, and the retention risk.
```

## Sources (read through search on 22 Nov 2026; direct fetches were blocked in this container)

- Lean community statement: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ and
  https://github.com/leanprover-community/riemann-hypothesis
- Clay: https://www.claymath.org/millennium/riemann-hypothesis/ and rules https://www.claymath.org/millennium-problems/rules/
- arXiv:2608.13637 (Alpöge, Furman): https://arxiv.org/abs/2608.13637
- Scientific American: https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/ ,
  https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/ ,
  https://www.scientificamerican.com/article/dueling-claims-of-riemann-hypothesis-proofs-emerge/
- Quanta: https://www.quantamagazine.org/updates/transformation/
- Nature: https://www.nature.com/articles/d41586-026-03812-7
- Vakil/Masullo: https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/ and audit
  https://github.com/dvgyl/masullo-grh-proof-audit
- Pratt et al.: https://arxiv.org/abs/1802.10521 ; Platt and Trudgian: https://arxiv.org/abs/2004.09765
- Reference video: https://www.youtube.com/watch?v=EU3u-uz5f1E ; 3Blue1Brown: https://www.youtube.com/watch?v=zqzk43bSdDI ;
  SciencePetr: https://www.youtube.com/watch?v=p0dPPhzRBm4
