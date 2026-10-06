# Project brief — 42 Folds to the Moon (logarithms)

| Field | Decision |
|---|---|
| Format | Long-form, 16:9, 1080p30. Planned narration about 7:00–7:45 (1,034 words at about 148 wpm), plus a 12 s end screen |
| Language / voice | English. The ElevenLabs voice and settings of the x³ film (Adam), for series continuity. Script: `audio/ELEVENLABS-SCRIPT.md` |
| Audience | Curious high-school and early-college learners, and adults who "never got logs". The channel's calculus lane; prerequisite for the course's e / exponential episode (A4) |
| Thesis | **A logarithm counts how many times you multiply.** It has three faces: *count* (folds), *compress* (zeros and scales) and *convert* (multiplying becomes adding) |
| In-video promise (0:45) | You will find numbers like 42 in your head, and see why earthquakes, your ears and your savings all count the same way. Paid at about 3:00 (Moon in your head), 4:40–5:50 (scales and senses) and 6:00–7:00 (savings) |
| Ending | Silent return to the sheet, then the next question: growth with no jumps, where the slope equals the height (e^x). End screen within 20 s of the payoff (course retention contract, rule 5) |

## Coverage

Every topic of the user-supplied reference is covered, in a different order, with different examples and an original metaphor. Additions are marked **new**.

| Topic | Ours |
|---|---|
| The log as the inverse of the power | Folds forward (2³ = 8 layers), then backward ("8 layers: how many folds?"), with role colours for base, target and answer (**new**) |
| Examples, log of 1, negative logs | log₁₀1000, log₃81 as letter-folds into thirds, log₅5; zero folds; *cutting* instead of folding for 1/8; a ruler with 1 at zero |
| Orders of magnitude, digits − 1 | Count the zeros; between-numbers; digits − 1 |
| Comparing huge and tiny | The sheet vanishes on a linear scale next to the Moon; 12.6 ticks on a log scale |
| **new:** mental estimation and change of base | 2¹⁰ ≈ 10³, so every ten folds adds three zeros, giving the Moon in your head (≈ 42); multiply by 3.3 to convert |
| Product → sum, division → difference | Folds add while layers multiply; unfolding subtracts |
| Napier, tables | 1614, twenty years of work, the look-up–add–look-up loop |
| **new:** the slide rule | Oughtred 1622: adding lengths multiplies (2 × 3 = 6); it flew on Apollo |
| Earthquakes, decibels, pH | ×10 seismograph swing and ×32 energy *shown* on a seismograph; a trillion inside 120 dB; lemon against water ×100,000 |
| Senses | Candles (ratios, not differences) and, **new**, piano octaves (doubling sounds like one step) |
| e and ln | Compounding $1 at 100 %: 2 → 2.25 → 2.61 → 2.71 → e; ln as "how long"; ln 2 = 0.693 |
| Rule of 72 | 69.3/r, then why bankers use 72: checked against exact annual compounding (**new**: 9 % → 8.04 years) |
| Growth and decay in nature | Bacteria, radioactive carbon, a loan |

## Constraints

- **Original work:** our script, our characters (two paper figures), our central metaphor (folding and cutting paper; the creased log ruler), our palette and layouts. The reference contributes **principles only** (`research/VISUAL-REFERENCE-STUDY.md`).
- **Retention contract** (course plan, section 5): at most 8 s of setup before the first payoff; no spoken recap; one recurring device (the vermilion accent always marks *the count*, the part that changes); end on the next episode's question.
- **Rigour:** `RIGOROUS_STEM_VIDEO_SYSTEM.md` gates. Every number is in `tools/verify_math.py`. No composition may stay identical for more than 1.4 s, and holds carry closed motion cycles.
- **Sync:** visuals lock to forced-aligned word onsets (`tools/force_align.py`, offline pocketsphinx); the lesson from the x³ film.
- **Mix:** voice first. Music 20 dB under speech and 12 dB in pauses; SFX 14 dB and 8 dB; per-hit ceilings (`make_audio.py --voice`).

## Relation to the existing log video

*But WHY Even Log Needed* (5.1 % CTR, 49.6 % viewed, 10k impressions) is one of the channel's three videos that meet both targets, and it is starved of reach, not weak. Publish this film as the course's log episode, and link the old one from the description and end screen. If YouTube's Test & Compare is used on the new video, it tests thumbnails only. The old video's numbers are the baseline to beat.

## Targets (hypotheses, unverified until Studio data exist)

CTR ≥ 4.5 %; average viewed ≥ 45 %; 30-second retention ≥ 75 %; no dip deeper than 8 points at any chapter turn.

## Pipeline and status

1. ✅ Reference style study, script, ElevenLabs text, fact check (44/44), packaging, retention plan, art direction, edit decision list.
2. ⏳ **User:** generate the narration from `audio/ELEVENLABS-SCRIPT.md` and upload the file.
3. Build: engine extensions (2D puppet rig, paper-fold primitive, log-zoom camera, ink-stroke text), scenes per `EDIT-DECISION-LIST.md`, sound design. Then forced alignment, a 540p proof, audits, the 1080p master, captions, covers and the QA report.
