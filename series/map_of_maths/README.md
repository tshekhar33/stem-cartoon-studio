# The Map of Maths (series 1)

A hub film and a seven-film series of 3:15-4:00 films, planned on 4 Dec 2026 from the owner's reference video
("6 Pillars of Mathematics: Everything Is Connected"), vidIQ data and our channel data.

**Status (6 Dec 2026).** Nothing is published; everything waits for the owner's review.

| Film | State | Where |
|---|---|---|
| Hub: All of Math Explained in 8 Minutes With One Number | built, 7:42 | `projects/all_of_math/` (QA: `FINAL-QA-REPORT.md`) |
| Short 1: In This City, π Is Exactly 4 | built, 41 s | `projects/all_of_math/SHORTS.md` |
| Short 2: Two random numbers, and π falls out | built, 30 s | `projects/all_of_math/SHORTS.md` |
| Film 1: In This City, Pi Equals 4 (And It's Not a Trick) | built, 3:30 | `projects/pi_city/` (QA: `FINAL-QA-REPORT.md`) |
| Film 2: This Fraction Fakes π to 6 Decimal Places | built, 3:20 | `projects/pi_fraction/` (QA: `FINAL-QA-REPORT.md`) |
| Films 3-7 | planned | `SERIES-PLAN.md` |

| File | What it is |
|---|---|
| `REFERENCE-TEARDOWN.md` | how the reference video works: timeline, the hook beat by beat, callbacks and promises, what transfers to our 3-minute films and what does not, and our 30-second hook template |
| `OUTLIER-PLAN.md` | the hub film planned as an outlier: what "outlier" means for us, the trend and search evidence, the title (scored), three thumbnails for Test & Compare, the beat sheet and the linted hook, the SEO pack ready to paste, the launch week with signals and actions, the day-by-day schedule |
| `SERIES-PLAN.md` | the series: why this shape, the hub film and the seven films (titles, thumbnails, cold opens, results), the series devices, hooks and beats per film, the calendar, the production route with a series version of Studio prompt 3, targets and decision rules, risks, the owner's decisions |

The reference's frames and transcript are kept out of the repository (`STUDIO-PLAYBOOK.md` section 3).

The hub's package lives in `projects/all_of_math/`: `covers_all.py` (the three thumbnails and the feed, 160 px and
search checks, written to `renders/all_of_math_v1/covers/`), `verify_hub.py` (every number the package shows) and
`design/hook_draft_v2.txt` (the hook's first draft), `script_source.py` (the narration) and
`audio/ELEVENLABS-SCRIPT.md` (what the owner pastes into ElevenLabs).
