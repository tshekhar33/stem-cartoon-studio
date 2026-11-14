# Odds That Lie: a Facebook series (plan)

**Status:** all 7 episodes built and checked; owner review pending. **Nothing posted.**

| Ep | Folder | Master (`renders/`) | Length |
|---|---|---|---|
| 1 | `ep1_dice/` | `odds_that_lie_ep1_v1_1080x1920_60fps.mp4` | 65.7 s |
| 2 | `ep2_coins/` | `odds_that_lie_ep2_v1_1080x1920_60fps.mp4` | 62.6 s |
| 3 | `ep3_birthday/` | `odds_that_lie_ep3_v1_1080x1920_60fps.mp4` | 62.6 s |
| 4 | `ep4_cards/` | `odds_that_lie_ep4_v1_1080x1920_60fps.mp4` | 66.3 s |
| 5 | `ep5_rain/` | `odds_that_lie_ep5_v1_1080x1920_60fps.mp4` | 70.1 s |
| 6 | `ep6_test/` | `odds_that_lie_ep6_v1_1080x1920_60fps.mp4` | 64.4 s |
| 7 | `ep7_casino/` | `odds_that_lie_ep7_v1_1080x1920_60fps.mp4` | 63.1 s |

Each folder has `README.md` (beats, QA), `FACT-CHECK.md`, `PACKAGING.md` (caption, cover, pinned comment), `captions.srt` and `output/`. One ElevenLabs generation per episode (6,118 characters in all); timing fixed in the edit.

**House rule learned here:** a two-line headline with a tall fraction gets shrunk by the headline height cap and reads too small on a phone; key fractions go in a single-line, full-size headline (Ep 4, 5 and 6 were re-rendered for this).

**Posting:** a backup to Chasing π. If Chasing π is slow by about 16 November, start this series in a different daily time slot (one a day, Ep 1 to 7), or run it after Chasing π if the challenge only counts one series.
**Why:** a backup series for the Facebook challenge (at least 5 reels of one series, each at least 60 s, reaching 10,000 qualified views within 15 days). Chasing π is the main series. Before relying on this one, check that the challenge counts a second series.
**Syllabus:** Class 10 probability (equally likely outcomes, complement), Class 12 probability (conditional probability, the multiplication rule, independent events, total probability, Bayes' theorem).

## The presenter: Pip
A stick figure rigged in 3D and drawn in 2D (`stickman.py`). Pip is the one talking: the mouth opens with the narration's loudness, and the head nods and the hands beat on stressed words. Motion that reads as human:
- walking plans real footsteps: planted feet never slide, legs are solved with two-bone IK, the pelvis bobs and sways, the arms swing against the legs, the body turns into the walk and back;
- standing, the weight drifts from foot to foot (the knees follow), the chest breathes, the eyes blink at irregular intervals;
- gestures (point, present, talk, shrug, think, fold, cross, cheer, wave, hands on hips) blend from wherever the hand already is, with ease-in-out, and throws use a wind-up and a follow-through;
- expressions: smile, grin, sly, think, worried, surprised.
Pip is decoration for the safe-zone check: hidden in the text-only proof.

## Rules
Everything in `../chasing_pi/SERIES_PLAN.md` ("Facebook rules for every episode") applies: no borders (full-bleed paper, `border_check.py`), text only in the safe zone (text-only proof), frame 0 already moving with the claim on screen and a payoff by 3 s, burned-in captions, at least 61 s, hook → idea → "Your turn" with a 3-2-1 → answer → cliffhanger and "PART N · TOMORROW". Tag: "ODDS THAT LIE · N/7". Voice: ElevenLabs `FSZ4QLofSALZxepAyq63`, stability 0.4, similarity 0.8, style 0.3, speed 1.03; one generation per episode, timing fixed in the edit.

## Episodes
| Ep | Hook | Idea | Your turn (answer) | Cliffhanger |
|---|---|---|---|---|
| 1 | "Roll two dice: seven comes up the most." | 36 equally likely outcomes; 7 has six ways (1/6); 2 and 12 one way each | 6 or 8? (the same: 5 ways each) | Is six heads in a row rarer than a mix? |
| 2 | "Six heads in a row? Just as likely as this." | 64 sequences, each 1/64; "a mix" is many sequences; the coin has no memory (independence) | Three heads in a row? (1/8) | 23 people and a shared birthday |
| 3 | "Just 23 people. Two probably share a birthday." | Complement: P(no match) = 365/365 × 364/365 × … falls below ½ at 23 people; 253 pairs | A class of 40? (very likely, about 89%) | Draw two cards without putting one back |
| 4 | "Two aces in a row: one in two hundred and twenty-one." | Conditional probability: 4/52 × 3/51 = 1/221 | Two hearts in a row? (1/17) | 50% rain Saturday, 50% Sunday: a wet weekend? |
| 5 | "Fifty percent plus fifty percent is not a hundred." | Independent days: wet-wet, wet-dry, dry-wet, dry-dry; P(some rain) = 1 − ¼ = ¾ | Three days at 50%: at least one wet day? (7/8) | A 99% accurate test says you're sick |
| 6 | "A ninety-nine percent accurate test says you're sick. You're probably not." | Bayes with 1,000 people: 1 sick, about 10 false positives: P(sick given positive) ≈ 9% | If 1 in 100 had it? (about half the positives are sick) | The casino never cheats |
| 7 | "The casino never cheats. It still wins." | Roulette: 18/37 to win on red; the house keeps about 1/37 of every bet over millions of spins; recap of the series | Which part fooled you most? (opinion, no countdown) | Series end |

Each episode's `lines.json` is locked just before its voice is generated.
