# Neutron & Numbers: Visual Mathematics Playbook

This is the working system for the channel's maths Shorts: research, curriculum, storytelling, style, verification, a backlog, pilots, analytics and a roadmap. The primary audience is US and UK students aged about 15–16 (CCSS Algebra I, Geometry and Algebra II; GCSE Years 10–11). NCERT Class 10 is mapped as well.

**The defining mechanic, "visual compression":**

> visual question → experiment → transformation → discovery → explanation → payoff.

One object, one continuous change, one rule you will not forget.

Start with **`EXECUTIVE_REVIEW.md`** for the decisions, then **`PROJECT_STATUS.md`** for what is done, what passed which gate, and what is still open.

## The numbered documents

| # | File | What it is |
|---|---|---|
| 01 | `01_CURRICULUM_ATLAS.md` | Method, a comparison of the three systems, alignment classes, coverage, unverified items, and tables of all 165 micro-concepts |
| 02 | `02_COMPETITOR_AND_RETENTION_RESEARCH.md` | Platform metrics, our own data and competitor patterns, with evidence classes A/B/C; what could not be observed |
| 03 | `03_SHORTS_STORYTELLING_SYSTEM.md` | The six beats, eight story structures (S1–S8), the opening, middle, payoff, subscriber conversion, script rules and the story gate |
| 04 | `04_VISUAL_AND_AUDIO_STYLE_GUIDE.md` | Frame and safe zone, colour roles, type, strokes, geometry, motion, Delta, narration, sound, production spec, kit components |
| 05 | `05_MATH_VERIFICATION_PROTOCOL.md` | The six verification layers, PASS/REVISE/FAIL, who verifies, a worked example |
| 06 | `06_PRIORITIZED_CONCEPT_BACKLOG.csv` and `06_RANKED_EDITORIAL_REPORT.md` | All 165 concepts scored (weights 20/25/20/15/10/5/5) and ranked into priorities A, B, C and Alternative format |
| 07 | `07_FIRST_15_SHORTS/` | 15 pilots (hooks, script, storyboard, verification, payoff, follow-up); `best3/` has production packs and PoC renders for P01, P02 and P05 |
| 08 | `08_SHORTS_ANALYTICS_AND_EXPERIMENTS.md` | Metrics, rolling baseline, diagnostic patterns A–F, experiments E1–E11, decision rules, weekly review |
| 09 | `09_CONTENT_ROADMAP.md` | A 12-week plan (3 Shorts a week plus 3 long videos), a lower-capacity alternative, operating rhythm, risks |
| 10 | `10_RESEARCH_SOURCE_REGISTER.md` | 327 registered sources, tiers, evidence quality, access conditions, unresolved gaps |

## Supporting folders

| Folder | Contents |
|---|---|
| `curriculum/` | `atlas_source.py` (edit concepts here), `build_atlas.py` (builds the matrix, backlog, coverage and report), `curriculum_matrix.csv`, `coverage_report.md`, and the objective CSVs for the US (168), UK (97) and NCERT (89 rows) |
| `research/curriculum_sources/` | Research notes for each system (access route, structure, uncertainties) |
| `research/learning_science/` | `learning_science.md` (15 sections, ranked design rules) and `misconceptions.md` (about 45 misconceptions) |
| `research/video_analysis/` | Platform metrics, competitor research, the competitor CSV (43 rows), own-channel evidence |
| `research/source_register/` | Five registers, `all_sources.csv`, `merge_sources.py` |
| `strategy/` | `retention_system.md`: frame-0 checklist, hook library H1–H8, hook rubric, risk points, fixes for patterns A–C |
| `production/` | `episode_blueprint.md` (template A–J) and `manim_components/nn_kit.py` (shared Manim kit) |
| `verification/` | `VERIFICATION_CHECKLIST.md`; `pilots/verify_pilots.py` and `verify_report.md` (56 of 56 computed checks pass) |
| `analytics/` | `tracking_template.csv` and `channel_history.csv` (data on record) |
| `roadmap/` | A copy of the prioritised backlog |

## Rebuild commands

```bash
cd neutron-numbers-math-playbook
python3 curriculum/build_atlas.py                 # matrix, backlog, coverage report, ranked report
python3 curriculum/build_atlas.py --tables        # domain tables for 01
python3 verification/pilots/verify_pilots.py      # pilot math checks -> verify_report.md
python3 research/source_register/merge_sources.py # all_sources.csv + counts
cd 07_FIRST_15_SHORTS/best3/P02_polygon_turns && manim -r 540,960 --fps 30 --disable_caching scene.py PolygonTurns
```

Dependencies are those already used by the repository: Python 3, NumPy, Manim CE 0.21, ffmpeg, and the Lexend and Commissioner fonts from `assets/fonts/`. Nothing new was installed for the playbook. SymPy was not available, so the polynomial identities are proved by exact rational grid evaluation instead (see `verify_pilots.py`).

## Relationship to the rest of the repository

- Existing projects, renders and playbooks (`projects/`, `renders/`, `SHORTS_PLAYBOOK_V2.md`, `SERIES_PLAN_COMPLEX.md`, `CHANNEL_GROWTH_PLAYBOOK.md`) are unchanged. The playbook reads them; it does not modify them.
- New renders from the pilots go to new versioned paths under `renders/` (each production pack names its path). Nothing is overwritten.
