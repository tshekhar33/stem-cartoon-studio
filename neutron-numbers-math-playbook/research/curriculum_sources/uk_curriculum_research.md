# GCSE Mathematics (England), Years 10-11: curriculum research

Prepared for Neutron & Numbers. Research dates: 2026-10-27 to 2026-10-31. Companion files are `curriculum/uk/uk_objectives.csv` (97 DfE statements) and `research/source_register/uk_sources.csv`. Source IDs (UK-Sxx) below refer to that register.

Evidence labels. "T1-mirror" means official text taken from a copy hosted somewhere reachable (GitHub), with an integrity check. "T1-via-search" means an official page was seen only through a web-search summary, never opened. "Model-knowledge-unverified" means background knowledge not checked in this session. From this environment, gov.uk, AQA, Pearson, OCR, WJEC, CCEA, SQA, DERA and school sites all failed with DNS errors. Only GitHub was reachable.

## (a) The DfE subject content document

**Identity and date.** The document is "Mathematics: GCSE subject content and assessment objectives", Department for Education, Crown copyright 2013, Reference DFE-00233-2013. The reference is printed on its last page (p.17). The PDF metadata gives creation on 31 October 2013 (Acrobat PDFMaker, title "GCSE Mathematics_final"), which fits a November 2013 publication. We did not see the gov.uk page date itself. One search summary called the content "June 2013", probably meaning an earlier draft (UK-S01, UK-S03).

**How we obtained the text.** We used a copy vendored in the GitHub repository OrthogonalMaffs/maffsgames (UK-S01, UK-S02). Its SHA-256, 647a751b...0ee6, matches the hash the repository records for the file at assets.publishing.service.gov.uk. We extracted the text with pdftotext. We read the typography glyph by glyph: bold from the font name, underline from the 0.9 pt rules drawn under the text. We then checked the result by rendering pages 6 to 8 as images. The repository's own JSON tier split agrees with our reading on 93 of 97 statements. It misses four underlines, in A3, A4, A17 and R1, all of which are visible in the rendered PDF.

**Structure.** The document has six parts: an introduction with the aims and four learning outcomes; subject content (Number N1-N16, Algebra A1-A25, Ratio, proportion and rates of change R1-R16, Geometry and measures G1-G25, Probability P1-P9, Statistics S1-S6, 97 statements in total); assessment objectives; and an appendix of formulae in three lists. List 1 is formulae students must know: the quadratic formula, the circle formulae, Pythagoras, the right-angle trigonometry ratios, the sine and cosine rules, and ½ab sin C. List 2 is formulae that "should be derived or informally understood": the trapezium, the prism, compound interest, and P(A or B) and P(A and B). List 3 is formulae that may be given in the exam: the cone, the sphere and the kinematics formulae. Number, Algebra and Geometry have sub-headings, which are kept in the CSV `strand` column.

**Tier typography: what the document actually says (verified, p.4).** The expectation is that:
- "All students will develop confidence and competence with the content identified by standard type"
- "All students will be assessed on the content identified by the standard and the underlined type; more highly attaining students will develop confidence and competence with all of this content"
- "Only the more highly attaining students will be assessed on the content identified by bold type. The highest attaining students will develop confidence and competence with the bold content."
- "The distinction between standard, underlined and bold type applies to the content statements only, not to the assessment objectives or to the mathematical formulae in the appendix."

Two nuances matter. First, underlined content is assessed for all students, including Foundation. The DfE wording does not say "harder forms are Higher". It says Foundation students are assessed on underlined content but are not expected to reach full confidence with it. Our CSV label "Foundation+Higher, harder forms Higher (underlined)" is the team's shorthand, not DfE wording. Second, the DfE never uses the word "tier". The mapping from bold content to the Higher tier is made by the awarding bodies.

**CSV tier counts.** 39 statements are standard (Foundation+Higher), 10 are wholly underlined, 11 are wholly bold, and 37 are mixed. Each mixed row in the CSV describes its split. The wholly bold (Higher-only) statements are A13, A15, A16, A20, R15, G8, G10, G22, G23, P9 and S3.

**Assessment objectives and weightings (verified, p.13).**

| AO | Description | Higher | Foundation |
|---|---|---|---|
| AO1 | Use and apply standard techniques | 40% | 50% |
| AO2 | Reason, interpret and communicate mathematically | 30% | 25% |
| AO3 | Solve problems within mathematics and in other contexts | 30% | 25% |

**CSV conventions.** Statement text is verbatim, apart from typeset maths, which is written as plain text (x^2, a/b, √, °). Original slips are kept, for example "identities inequalities", "record describe and analyse", and the unclosed bracket in N3, which is marked [sic]. All 97 rows are `T1-mirror`.

## (b) Awarding bodies, specification versions and formulae sheets

- **AQA GCSE Mathematics (8300)**: for teaching from September 2015, with exams from 2017. A search snippet labels the current specification Version 1.1, with an implausible "September 2026" date that needs checking (UK-S04). AQA's subject-content pages use the DfE codes, for example N1, S6 and G25 (UK-S05). A third-party extraction lists all 97 codes in the AQA specification, plus AQA's own labels "Basic foundation content", "Additional foundation" and "Higher content only" (UK-S09). The `aqa_ref` column is filled on that basis.
- **Pearson Edexcel GCSE (9-1) Mathematics (1MA1)**: Issue 2, first teaching September 2015, first certification June 2017. No later issue was found (UK-S06). It has three papers per tier (1F/2F/3F or 1H/2H/3H), each 1 hour 30 minutes and 80 marks. Paper 1 is non-calculator. Foundation covers grades 1-5 and Higher covers 4-9. AQA uses the same three-paper, 80-mark structure. The specification lists content by DfE code, and a third-party extraction shows all 97 codes (UK-S10). The `edexcel_ref` column is filled on that basis.
- **OCR GCSE (9-1) Mathematics (J560)**: we saw Versions 1.1 (April 2018), 1.2 (January 2020) and 1.4 (July 2021). An amended specification was reported in August 2025, but its version number was not seen (UK-S08). OCR uses its own references, for example 1.01a "Four rules", grouped in sections OCR 1-12. We found no published mapping to DfE codes (UK-S11), so `ocr_ref` is left blank throughout.
- **Formulae sheets**: Sheets were introduced as Covid support for 2022 and 2023 and extended to 2024. In that decision the DfE announced on 16 November 2023, and 95% of respondents supported it (UK-S13). On 3 October 2024 the DfE confirmed that students would not have to memorise maths formulae in 2025, 2026 and 2027, and Ofqual made it a requirement (94% support) (UK-S12). AQA says its 2027 sheet will be an insert with every paper. OCR said its 2027 sheets would be published by 1 September 2026 (UK-S14, UK-S15). **2028 onwards is unresolved.** AQA (March 2026) points to an Ofqual consultation. Two Cognito pages contradict each other, one saying the sheets are kept for the lifetime of the current specifications and the other saying they are removed from 2028 (UK-S16). The DfE appendix still says the List 1 formulae "must not be given", so the exam-time sheet is a temporary override.

## (c) Typical Year 10 and Year 11 progression

There is no national scheme of work. Schools choose a scheme, often White Rose Maths, an awarding-body scheme, or their own. White Rose publishes free termly schemes for secondary years. Each term has two half-term blocks under a common theme. One school's Year 10 autumn starts with "Congruence, Similarity and Enlargement" (UK-S17). We could not reach whiterosemaths.com, so its block order is unverified. Pearson publishes 2-year, 3-year (Issue 4, September 2025) and post-16 schemes keyed to specification references (UK-S07). AQA publishes route maps, but we found none we could open. Many schools start GCSE content in Year 9; that is why 3-year schemes exist.

Commonly observed pattern (model-knowledge-unverified). Year 10 consolidates number, algebraic manipulation, linear graphs, ratio and proportion, angles, Pythagoras and right-angle trigonometry, and probability. Year 11 adds quadratics, simultaneous equations, and Higher-only topics such as circle theorems (G10), vectors proof (G25), the sine and cosine rules (G22), histograms (S3) and functions (A7). Spring and summer of Year 11 are given to mocks and revision, with exams in May and June. **Implication for us:** sequence videos by DfE code and tier, not by a claimed national order.

## (d) Other UK nations

- **Wales:** WJEC's made-for-Wales **GCSE Mathematics and Numeracy (Double Award)** started first teaching in September 2025. It is worth two GCSEs, and no single award exists. WJEC states a first award in November 2026, graded A*A* to GG. A 2023 Qualifications Wales announcement said 2027 (UK-S18, UK-S19). It is not the England 9-1 GCSE.
- **Northern Ireland:** **CCEA GCSE Mathematics (2017)** has Foundation and Higher tiers and keeps A*-G letter grades. Candidates take one unit from M1-M4 and one completion test from M5-M8. The exact unit-to-tier mapping is unconfirmed (UK-S20). Some NI schools may take English boards' GCSEs; we did not verify this.
- **Scotland:** there is no GCSE. The comparable course is **SQA National 5 Mathematics** (C847 75), SCQF level 5, 24 credit points, valid from session 2023-24 (UK-S21). A weak third-party page says SQA became Qualifications Scotland on 1 February 2026. This is unverified.

## (e) Comparison with US Grade 10 and NCERT Class 10

The sources only partly allow this, so the rest is left to the team.
- **NCERT Class 10** (sibling note, UK-S24): one textbook with 14 chapters (Revised Edition, October 2022). Real numbers, polynomials, quadratics, arithmetic progressions, coordinate geometry, trigonometry and its applications, circles, mensuration, statistics and probability all fall in one year. GCSE Years 10-11 is a two-year course with tiers, and its spread is wider: it includes vectors, iteration, histograms, sampling, rates of change and set notation, and only the Higher tier covers trigonometry beyond right angles (model-knowledge-unverified beyond the chapter list).
- **US Grade 10** (sibling note still in progress): commonly a Geometry course, under Common Core high-school conceptual categories rather than grade-level standards (model-knowledge-unverified). GCSE spreads geometry across both years and mixes it with algebra, statistics and probability, so a single US "Grade 10 geometry" video maps onto several DfE codes (for example G1-G25 and R12).

## (f) Open uncertainties

1. The gov.uk original was never fetched. Its provenance rests on the mirror's recorded hash, the PDF's internal reference and metadata, and agreement with AQA and Edexcel snippets (N1, G10, G25, S6). We also could not check whether gov.uk has issued a later revision.
2. Board references for AQA and Edexcel rest on third-party extractions (tier 4), plus a few official codes seen via search. No row was checked against the board PDFs.
3. Current specification versions: the AQA v1.1 date looks anomalous, Edexcel Issue 2 may not be the latest issue, and the OCR version number after the August 2025 amendment is unknown.
4. Formulae sheets for 2028 and later are unresolved, and sources conflict.
5. The Curriculum and Assessment Review (5 November 2025) recommends at least 10% less GCSE exam time and keeping exams (UK-S22). Its effect on maths content and timing is unknown, and the 2013 content still governs the 2026 and 2027 exams.
6. Regional details are unconfirmed: the CCEA unit-to-tier mapping, the WJEC first-award date (2026 or 2027), and the Qualifications Scotland rename.
7. The Year 10/11 order is not verified against any published scheme.
8. The CSV underline label is a team convention, and the DfE's actual meaning of underlined content is given in (a).
