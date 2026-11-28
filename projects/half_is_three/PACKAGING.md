# Packaging: 1/2 = 3 (And It's Not A Trick)

Drafted 28 Nov 2026 from the owner's Studio chain (package 4, "The Verified Paradox"). **Nothing is published.** The
owner decides. Chapters and the description follow the recording.

## The evidence

From the owner's data (`CHANNEL_GROWTH_PLAYBOOK.md` section 8): packages that promise a bizarre result, a secret or a
shortcut win ("way weirder than you think" 4.17 % CTR; "Shortcut Feels Like Cheating" 4.90 %); "Why …" titles averaged
under 2 %; 77.6 % of viewers watch on phones, so the cover must read at 160 px.

## Covers (`covers_half.py`, `renders/half_is_three_v1/covers/`)

The owner chose a Studio-generated cover for package 4, but the image did not reach this session. **Cover A is built
from the package's own description**; if the chosen image differs, send it and A is rebuilt to match.

| Cover | What it shows | Text |
|---|---|---|
| A | package 4 as described: black, one white 1/2 = 3 (Latin Modern bold), the "=" underlined twice in glowing orange, an emerald "100% PROVEN" badge | 2 words |
| B | A, with Pip big on the right pointing at the 3, surprised, "!" (the face test, as determinants cover B) | 2 words |
| C | no badge: 1/2 = 3 small, the five-mark dial with its needle on 3 (the film's hook prop), and 0.5 crossed out in red | none |

All three read at 160 px (`legibility_160px.png`); the duration badge covers nothing (`feed_check_dark.png`,
`feed_check_light.png`). The equation is true on a 5-hour clock (2 × 3 = 6 = 1), which the film shows by 0:20, so
"100% PROVEN" is honest; the title's "(And It's Not A Trick)" is paid off at 0:08 ("No camera tricks, and no illegal
algebra cheats") and proved at 1:50.

**Title and cover repeat each other.** Both carry "1/2 = 3". The title lint only WARNs on this (Median's top videos
repeat the title on the cover), but the owner asked earlier for packages that do not repeat. Cover C is the
complement: the title says the claim, the cover shows the clue (a dial) without the words.

## Titles (`title_lint.py`)

| Title | Chars | Lint | Why |
|---|---|---|---|
| **1/2 = 3 (And It's Not A Trick)** (the owner's pick) | 30 | WARN (< 40) | the bizarre result plus the anti-clickbait promise; short reads whole on a phone |
| Half Equals Three (And It's Not A Trick) | 40 | PASS | the same, in words, so it does not repeat the cover's equation |
| 1/2 = 3: The Division Secret Hiding in a Clock | 46 | PASS | the secret angle; names the clock, a clue that keeps the gap open |
| Division Is Way Weirder Than You Think | 38 | WARN (< 40) | the 4.17 % phrase; names the subject, the cover shows the weird result |

**Ranked:** keep the owner's title. If Test & Compare can test titles on this account, test it against "Division Is
Way Weirder Than You Think": the two motivations differ (a claim to check, against a subject that turns out strange).

## Test & Compare

Run **A against C** under the owner's title: it tests a promise badge ("100% PROVEN") against a visual clue (the dial),
the question this channel has not tested yet. Hold B for the next test (A against B tests Pip's face, the
determinants test; use whichever wins there).

## Hook pays off the package

0:00 the cover's picture (1/2 = 3, the orange underline, the badge); 0:04 the dial scale reads 3 for ½; 0:08 "No
camera tricks" with ÷ 0 crossed out; 0:11 the badge stamps on at "verified"; 0:20 the dial becomes five lily pads and
the question "1 ÷ 2 = ?" is on screen.

## Still to do

- The owner decides the queried lines (`research/STUDIO-AI-REVIEW.md`: one wrong line, p3), and records
  `audio/ELEVENLABS-SCRIPT.md`.
- Send the chosen cover image again if cover A does not match it.
- After the recording: chapters, the description and the pinned comment, from the measured times.
