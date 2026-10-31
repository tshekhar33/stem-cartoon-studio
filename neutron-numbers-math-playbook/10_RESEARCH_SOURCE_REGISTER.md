# 10: Research source register

Every source used anywhere in the playbook is registered in one of five CSVs in `research/source_register/`, with the same 11 columns:

> source_id, title, author_org, url, published_or_revised, accessed, tier, claim, evidence_quality, limitation, implication

`research/source_register/merge_sources.py` merges them into `all_sources.csv` (with a `register` column), normalises the tier labels, buckets the evidence quality, and checks that IDs are unique. Re-run it after any edit.

| Register | File | Sources | ID prefixes | Used by |
|---|---|---|---|---|
| US curriculum | `us_sources.csv` | 24 | US-S | `curriculum/us/`, `01` |
| UK curriculum | `uk_sources.csv` | 24 | UK-S | `curriculum/uk/`, `01` |
| NCERT / CBSE | `ncert_sources.csv` | 21 | NC, CB, MR, SS, NW, UR | `curriculum/ncert/`, `01` |
| Video, platform and competitor | `video_sources.csv` | 79 | P (official platform), C (competitor), R (research), T (third-party) | `02`, `08`, `research/video_analysis/` |
| Learning science and misconceptions | `learning_sources.csv` | 179 | LS (106), MC (73) | `03`, `04`, `05`, `research/learning_science/`, the pilot files |
| **Total** | `all_sources.csv` | **327** | no duplicate IDs | |

## 1. Source tiers (normalised)

The five research passes labelled tiers slightly differently. The merge script maps them to one scale:
- **T1:** official or primary (a standards body, an awarding body, the DfE, NCERT/CBSE, a YouTube Help page or blog), or a mirror of it.
- **T2:** peer-reviewed research.
- **T3:** reputable secondary sources: press reporting an official statement, education-department pages, and NCERT "secondary-site" summaries.
- **T4:** third-party trackers, vendor blogs and aggregators.
- **T5:** creator or platform pages about a single channel.

| Register | T1 | T2 | T3 | T4 | T5 | Unreachable |
|---|---|---|---|---|---|---|
| US | 16 | 2 | 3 | 3 | — | — |
| UK | 16 | — | 3 | 5 | — | — |
| NCERT / CBSE | 14 | — | 6 | — | — | 1 |
| Video and platform | 15 | 24 | 7 | 22 | 11 | — |
| Learning science | 32 | 99 | 28 | 20 | — | — |

## 2. Evidence quality (bucketed from each row's own label)

| Register | Verified / high | Partly verified / medium | Low | Not accessed | Unverified | Other |
|---|---|---|---|---|---|---|
| US | 13 | 7 | 1 | 1 | — | 2 |
| UK | 16 | 6 | 1 | — | — | 1 |
| NCERT / CBSE | 4 | 9 | 3 | 5 | — | — |
| Video and platform | 32 | 39 | 8 | — | — | — |
| Learning science | 135 | 41 | — | 2 | 1 | — |

**How to read these numbers.**
- **"Verified"** means the bibliographic facts (authors, year, venue, and the claim where stated) were confirmed by search, or the text was read from a mirror whose provenance is recorded.
- It does **not** mean that the full text was read. Almost every source was seen as an abstract, a search extract or a mirror, because the official hosts were unreachable from this environment (see §3).
- Effect sizes that appeared only in secondary summaries are marked "(secondary)" in `learning_science.md`.

## 3. Access conditions (why so much is "via search" or "mirror")

This environment's network policy blocked the official hosts by DNS, for example:
- corestandards.org, achievethecore.org, oregon.gov;
- gov.uk asset pages (the PDF was read from a hash-matched mirror);
- ncert.nic.in, cbseacademic.nic.in;
- support.google.com, blog.youtube, youtube.com;
- arxiv, substack and most publishers.

Reddit refused requests. The research passes worked around this with:
- **GitHub mirrors:** the CCSS Moodle export and inBloom CSV, the DfE PDF (SHA-256 matched), and the NCERT textbook text extractions.
- **Search-engine extracts:** for platform definitions, competitor titles and views, and paper abstracts.

Every row records which route was used. The network policy is set in this cloud environment's settings, not by the playbook. Allowing those hosts would let a future session upgrade many "via search" rows to directly read text.

## 4. Strength of evidence behind the main decisions

| Decision | Strongest sources | Overall |
|---|---|---|
| Fix the first 1–2 s before anything else | Own Studio data (OWN); YouTube's "stayed to watch" definition (P-01, P-03) | B (n = 3) + official definition |
| Only true claims; close the gap inside the Short | Loewenstein 1994 (R-01/LS-062), clickbait credibility (R-24), LS §14 | A (lab) / C (feed) |
| Refutation structure for misconceptions | Schroeder & Kucera 2022 (LS-067), Danielson 2024 (LS-068), Adams 2014 (LS-074) | A (science text) / B (math video) |
| One continuous object, residue on screen | Höffler & Leutner 2007 (LS), Leahy & Sweller (LS), film-cut research (R-22, R-23) | A / B |
| Generality line and morphing in visual proofs | Inglis & Mejía-Ramos 2009 (LS-083), Mason & Pimm 1984 (LS-087) | B |
| No music under narration (E11) | Moreno & Mayer 2000 (LS-127), Sundararajan & Adesope 2020 (LS-011) | A for direction, C for our pad level |
| Curriculum alignment of all 165 concepts | US-S02/S03 (mirrors), UK-S01 (hash-matched DfE PDF), NCERT MR-02/03 (mirrors) | T1-mirror wording; course placement partly secondary |
| Named school rules convert better | Own data only | B− (n = 3) |

## 5. Unresolved gaps (ranked by how much they block decisions)

1. **Competitor first frames and openings.** These were not observed for any Short (`02` §0). The fix is to watch them by hand, or to allow the video hosts.
2. **Our own retention curves and geography.** These have not been exported (`08`, E0 in `09` week 1).
3. **Official texts read directly.** Upgrade the T1-mirror and T1-via-search rows when the hosts are reachable. Start with: CCSS Appendix A (course placement), the YouTube Help pages (metric definitions), and the CBSE 2026-27 syllabus PDF.
4. **Misconception prevalence.** Most specific error forms are B or C for prevalence (`misconceptions.md`). Trig ratio size-independence, circle theorems and Pythagoras' converse rest on weak sources. Pilot those with comment polls.
5. **AI-narration trust.** There is no peer-reviewed study of disclosed AI narration in educational video (LS §14, LS-125 T4 only). Check the current YouTube disclosure policy before launch.
6. **vidIQ data.** Not used. The connected account had 4 credits, and the owner's second account needs a reconnect (`SERIES_PLAN_COMPLEX.md`).

## 6. Citation rules for future work

- Cite by source ID in every document (e.g. "LS-067", "P-03", "UK-S01").
- A claim with no registered source must be labelled `model-knowledge-unverified` where it appears.
- Never cite a retention figure, transcript, page number or curriculum code that was not observed. If it is unknown, write "not observed".
