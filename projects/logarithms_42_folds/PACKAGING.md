# Packaging — 42 Folds to the Moon

## Packaging v2 (14 Oct 2026): supersedes the v1 sections below

Built from `MEDIAN_TEARDOWN.md` and the amended gates in `CHANNEL_GROWTH_PLAYBOOK.md` §3–4. The pattern: the title asks the full question, and the thumbnail shows its core (a small kicker over a big payload). Each thumbnail names the object, puts the one yellow accent on the surprising number, and carries the series mark. All three use colour scheme C (black night sky + yellow), which matches the film's night-sky ending. If the series colour test picks another scheme, change `PALETTE` in `covers_v2.py` and re-run.

**Files.** Covers are in `renders/logarithms_42_folds_v1/covers_v2/`, built by `covers_v2.py`. Each concept comes as:
- a 3840×2160 PNG master;
- a 3840×2160 JPEG, about 0.3 MB;
- a 1280×720 JPEG.

All JPEGs are under YouTube's long-standing 2 MB thumbnail limit. Use the 4K JPEG if the upload dialog accepts it, and the 1280×720 one otherwise. Two checks sit beside them: `feed_check_dark.png` (each cover with its paired title, as on a phone in dark mode) and `legibility_160px.png`.

| Slot | Thumbnail | Paired title | Chars | Lint |
|---|---|---|---|---|
| **A (lead)** | WHY ONLY / **42** FOLDS?: a paper column rising to the Moon | **Why Only 42 Folds of Paper Would Reach the Moon** | 47 | WARN: echoes "only" and "folds" from the thumbnail on purpose |
| B | log₂( Moon ) ≈ **42** / HOW MANY TIMES?: the equation as the hero object | What a Logarithm Actually Counts: 42 Folds to the Moon | 54 | WARN: thumbnail load 5, because "log" counts as a word |
| C | FOLDS TO THE MOON / ~~1,000,000~~ **42**: the bet from the hook, the wrong guess struck out | How Many Times Must You Fold Paper to Reach the Moon? | 53 | WARN: echoes "moon" |
| (variant of A) | as A | Why Only 42 Folds of Paper Reach the Moon – It's a Logarithm | 60 | WARN: echo |

**Recommendation.**
- **Publish with title A.** Run Test & Compare on thumbnails A, B and C; all three read correctly beside title A.
- Title A follows Median's strongest form, "Why [familiar claim]". The claim (fold paper 42 times and you reach the Moon) is one many viewers have already met, and "only" carries the surprise.
- The title promises nothing the film does not deliver:
  - fold 42 reaches the Moon at 0:28;
  - "would" matches the film's line "Real paper gives up after about a dozen folds";
  - "only" matches the hook's bet ("A thousand? A million?").
- Keep **title B** for search. "Logarithm" also goes in the first line of the description, in the chapters, and in the first spoken minute.
- Use **title C** only if A loses a later title test.

**Accuracy.**
- Cover B says "≈ 42", not "= 42". log₂(384,400 km ÷ 0.1 mm) = 41.8, so 42 is the number of whole folds needed.
- Fold 42 gives 439,805 km against 384,400 km to the Moon (`FACT-CHECK.md`).
- The struck-out 1,000,000 is the guess the hook invites, not a claim.

**Not done.** Nothing is uploaded. Test & Compare picks its winner by watch-time share; record the result in the postmortem.

---

## v1 (kept for history)

## Titles (linted with `courses/calculus_visual_intuition/tools/title_lint.py`, thumbnail text "42")

| | Title | Chars | Lint |
|---|---|---|---|
| **Primary** | Why 42 Folds of Paper Would Reach the Moon | 42 | PASS |
| Search variant | 42 Folds to the Moon: What a Logarithm Actually Counts | 54 | PASS |
| Alternative | Fold Paper 42 Times and It Reaches the Moon. Here's Why | 55 | PASS |
| Channel-pattern | This Visualization Makes Logarithms Click | 41 | PASS (borrows the frame of the channel's 2.8M-impression hit) |
| Rejected | What a Logarithm Actually Counts | 32 | WARN (< 40 chars; abstract, no object) |

**Reasoning:** the primary title names a concrete object (paper), a surprising number (42) and a destination (the Moon). It opens a loop that the first 30 seconds close, which matches the course rule that the first seconds deliver what the title promises. "Logarithm" goes in the description, the chapters and the first spoken minute, where search can find it without costing browse CTR. Read the title aloud once before publishing (manual gate).

## Thumbnails (one object at two-thirds of the frame, one accent, 0–3 tokens)

| | Composition | Tokens |
|---|---|---|
| **A (lead)** | A column of folded paper rises diagonally from a desk (bottom-left, warm paper tones) into a darkening sky. The Moon sits top-right, with a thin vermilion line touching it. A big vermilion **42** sits mid-left, ink-outlined, with a paper shadow. | "42" |
| B | Close-up of two paper-figure hands holding a single sheet edge-on, the Moon behind, blurred. Small vermilion "42?" | "42?" |
| C | The equation as an object: `log(` + a drawn Moon + `) = 42`, on paper, with the Moon cut from paper. | "log", "=", "42" |

Check A and B at 160 px wide. Neither title repeats a thumbnail word (the linter ignores digits). Run Test & Compare with A against B for the first 5,000 impressions.

## Short (cut from the hook)

A vertical 9:16 Short of about 40 s, made from the hook: sheet → bet → exponential pull-back → Moon → "That forty-two is a logarithm." It ends on the question "how many times?" and links to the long video as its related video. The long video's first 10 seconds deliver what the Short promised (course plan, section 5).

## Description, first lines (draft)

> How many times would you have to fold a sheet of paper to reach the Moon? The answer, 42, is a logarithm. This video builds logarithms from that one question, "how many times?": folds, zeros, the slide rule that flew on Apollo, earthquakes, decibels, pH, your senses, the number e and the rule of 72.

Chapters (timestamps filled in after the narration is measured):
- Paper to the Moon
- The backward question
- Count the zeros
- Multiplying by adding
- Scales that count
- e and the natural log

## End screen and pinned comment

- **End screen** (last 12 s): the next course episode (e^x, "slope equals height") plus the existing *But WHY Even Log Needed*.
- **Pinned comment:** "Did your guess beat 42? Tell us the number you locked in." This prompts viewers to comment on the bet without claiming what most people guess.
