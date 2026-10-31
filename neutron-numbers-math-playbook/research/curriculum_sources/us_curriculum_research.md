# What "Grade 10 maths" means in the United States

Prepared for Neutron & Numbers (US and UK student audience). Research dates: 2026-10-27 to 2026-10-31.

Companion files:
- `curriculum/us/us_objectives.csv`: 168 rows. That is 142 high-school CCSS standards and sub-standards (137 non-plus and 5 selected plus standards) and 26 grade-8 prerequisite rows.
- `research/source_register/us_sources.csv`: 24 sources. Source IDs below (US-Sxx) refer to that file.

## Summary for the channel

- The US has no national Grade 10 syllabus. States set their own standards. Most states adopted the Common Core State Standards for Mathematics (CCSS) from 2010, and several have since rewritten or renamed them.
- CCSS does not assign high-school standards to a grade. Every high-school standard in the mirror we used is tagged "Grade levels 09, 10, 11, 12". Grade placement comes from how courses are arranged.
- In the CCSS "traditional pathway" (Algebra I, then Geometry, then Algebra II), Geometry is the course most commonly taken in grade 10. That is a convention, not a rule. Students who take Algebra I in grade 8 take Geometry in grade 9. Students in integrated pathways take Mathematics II in grade 10, which mixes algebra and geometry.
- For a "Grade 10" video series, the safest label is "high-school Geometry (usually grade 10)". Do not label a standard "Grade 10" unless a specific state or course puts it there.

## (a) Why there is no national Grade 10 syllabus

Education in the US is controlled by the states. Federal law forbids federal control of curriculum. The Every Student Succeeds Act (ESSA, December 2015), section 8526A, codified at 20 U.S.C. 7906a, bars federal officials from mandating, directing or controlling state or local curriculum. It also bars them from requiring or rewarding adoption of the Common Core or any similar multistate standards. 20 U.S.C. 7907 adds that federal staff may not endorse, develop or require any curriculum (US-S10; https://www.govinfo.gov/link/uscode/20/7906a, read as a search extract).

So there are three separate layers:
1. **Standards.** These are set by each state, for example CCSS-based standards, the Texas TEKS or Florida B.E.S.T.
2. **Courses and pathways.** These are set by states and districts, for example Algebra I, Geometry and Algebra II, or Mathematics I to III.
3. **Curriculum materials and pacing.** These are chosen by districts and schools.

CCSS itself was a state-led project of the NGA Center and CCSSO, released in June 2010 (US-S01). The Congressional Research Service reported that, as of June 2014, 43 states, DC, four outlying areas and DoDEA had at some point adopted CCSS. In that count, "adoption" meant taking 100% of the standards and adding at most 15% (US-S11, 2014-09-15). Some states later repealed or rewrote the standards. Florida, for example, replaced its CCSS-based standards with B.E.S.T. in 2020 (US-S14). We did not find a reliable current count.

## (b) How the CCSS high-school standards are organised

**Codes.** A code such as `HSG-C.A.2` reads as: High School, Geometry conceptual category, Circles domain, cluster A, standard 2. A lettered suffix marks a sub-standard (for example `HSA-SSE.A.1a`). These codes appear in the official URL paths, such as http://www.corestandards.org/Math/Content/HSG/C/A/2/. In 2026 search results the same paths appear under https://www.thecorestandards.org/.

**Conceptual categories.** The content standards fall under five categories: Number and Quantity (N), Algebra (A), Functions (F), Geometry (G) and Statistics and Probability (S). Modeling is a sixth category with no standards of its own. Instead, modeling standards are marked with a star (★) throughout the other categories. This six-category description is model knowledge: the official introduction was not reachable. It is consistent with what the mirrors show.

**Where the star appears.** The mirror shows the star at three levels:
- on single standards, such as A-SSE.A.1, F-IF.B.4 and G-SRT.C.8;
- on whole domain headings, such as "Quantities*", "Creating Equations✭" and "Linear, Quadratic, & Exponential Models*" (US-S02);
- on the whole Statistics and Probability category, so none of its standards carries a star of its own. Our evidence is a search extract of the authors' 2012 Progressions draft (US-S08).

The CSV sets `modeling_star=Y` wherever a star applies at any of these levels: 67 of 168 rows. Sub-standards inherit the star of their parent standard.

**Plus standards (+).** Plus standards are additional mathematics for students heading to advanced courses such as calculus, advanced statistics or discrete mathematics. A transcription of Appendix A quotes its legend as saying they are "not necessarily expected to be addressed on high stakes assessments" (US-S06, secondary). Following the brief, the CSV keeps only the plus standards commonly taught in Geometry: G-SRT.D.9, G-SRT.D.10, G-SRT.D.11, G-C.A.4 and G-GMD.A.2.

**Size.** The CCSS high school has 156 standards counted at standard level, not counting lettered sub-standards (156 rows in US-S04).

## (c) Appendix A pathways and what "Grade 10" usually means

CCSS Mathematics Appendix A, "Designing High School Mathematics Courses Based on the Common Core State Standards" (2011), offers model course sequences. It does not mandate them (US-S09, Oregon-hosted copy: https://www.oregon.gov/ode/educator-resources/standards/mathematics/Documents/math-appendix-a-model-course-pathways.pdf. We saw this only in search extracts; the fetch failed).

- **Traditional pathway: Algebra I, Geometry, Algebra II.** Fourth courses such as Precalculus follow. We take course placements from a standard-by-standard transcription of Appendix A's tables (US-S06). It places:
  - all non-plus Geometry standards, plus S-CP, in **Geometry**;
  - the plus standards G-SRT.D.9 to D.11 and G-C.A.4 inside Geometry;
  - G-GMD.A.2 only in the fourth-course column;
  - most of S-ID, N-RN, N-Q, linear and exponential F-LE, and quadratic A-REI in **Algebra I**;
  - N-CN, polynomial A-APR, F-TF, S-IC, S-ID.4 and F-LE.4 in **Algebra II**;
  - many A-SSE, A-CED, F-IF and F-BF standards in **both** Algebra I and Algebra II (`typical_course=multiple` in the CSV).
- **Integrated pathway: Mathematics I, II and III.** These courses cover the same standards, rearranged so each year mixes algebra, functions, geometry and statistics. In California the choice between pathways is made by each district (US-S18). We did not read the exact contents of Mathematics II. From memory, it centres on quadratics plus similarity, right-triangle trigonometry, circles and probability. This is flagged as unverified.
- **Acceleration.** Appendix A also describes compacted or accelerated options. In these, the content of grade 7, grade 8 and Algebra I is completed in grades 7 and 8 (US-S09, US-S21 Massachusetts DESE 2017). An EdSource report quotes Appendix A warning against accelerating students too early (US-S23).

**Evidence that Geometry is typical in grade 10, and the exceptions:**
- The traditional sequence Algebra I (grade 9), Geometry (grade 10), Algebra II (grade 11) is the default these documents assume. Texas, for example, makes Algebra I a prerequisite for Geometry (US-S12).
- The NAEP High School Transcript Study found that about 20% of 2005 graduates took Algebra I before grade 9 (US-S07). Those students usually meet Geometry in grade 9 and Algebra II in grade 10. The figure is dated, and we found no recent national grade-by-course table.
- Integrated-pathway students take Mathematics II in grade 10, not a Geometry course.
- Courses with the same title vary a lot in rigor (US-S07, US-S24).

**What the CSV does.** `typical_course` records the Appendix A traditional-pathway course. `typical_grade_note` explains the usual grade and the exceptions. No row is labelled "Grade 10".

## (d) State examples

| State | Official name | Based on CCSS? | Notes for Geometry |
|---|---|---|---|
| Texas | Texas Essential Knowledge and Skills (TEKS), 19 TAC Chapter 111; Geometry is §111.41, "Geometry, Adopted 2012 (One Credit)" | No. Separate state standards; that Texas never adopted CCSS is model knowledge, not directly sourced here | Approved April 2012, effective 2012-09-12; high-school implementation from 2015-16; Algebra I is a prerequisite (US-S12). There is no state Geometry exam (see e). |
| Florida | Benchmarks for Excellent Student Thinking (B.E.S.T.) Standards for Mathematics | No longer. Adopted 2020-02-12, replacing the earlier CCSS-coded Mathematics Florida Standards (MAFS, e.g. "MAFS.912.S-CP.2.6 (Archived Standard)" on CPALMS) | Geometry benchmarks use their own codes (MA.912.GR...) (US-S14). There is a state B.E.S.T. Geometry EOC from 2022-23 (US-S15). |
| New York | New York State Next Generation Mathematics Learning Standards | Yes, derived from CCSS. Adopted by the Board of Regents 2017-09-11; codes keep the CCSS shape with course prefixes (e.g. AII-S.CP) | Conditional probability (S.CP) sits in Algebra II (US-S17), whereas Appendix A puts it in Geometry. First Next Generation Geometry Regents exam: June 2025 (US-S16). |
| California | California Common Core State Standards: Mathematics (CA CCSSM) | Yes. Adopted August 2010 and modified 2013-01-16; California additions are marked "CA" | Higher mathematics is organised into traditional (Algebra I, Geometry, Algebra II) and integrated (Mathematics I to III) model courses; districts choose (US-S18). New Mathematics Framework approved 2023-07-13 (US-S19). We did not identify the specific CA additions in Geometry. |

## (e) Assessment context (sourced items only)

- **Texas.** Graduation requires five STAAR end-of-course exams. Algebra I is the only mathematics exam among them. HB 5 (2013) cut the number of EOCs from 15 to 5 (US-S13).
- **Florida.** Students completing Algebra 1 or Geometry from 2022-23 take the computer-adaptive B.E.S.T. EOC (US-S15).
- **New York.** New Regents exams follow the Next Generation standards: Algebra I from June 2024, Geometry from June 2025, Algebra II from June 2026 (US-S16).
- **SAT.** The digital SAT Math section has four content domains: Algebra; Advanced Math; Problem-Solving and Data Analysis; and Geometry and Trigonometry (US-S20). Secondary sources put them at about 35%, 35%, 15% and 15% of questions. We did not see the official table values. On these figures, Geometry and Trigonometry is a small share of the SAT.

## (f) Open uncertainties

1. **Official text not read directly.** corestandards.org, thecorestandards.org, achievethecore.org, oregon.gov and other official hosts failed with DNS errors. All 168 rows are `T1-mirror`, read from a 2017 Moodle export of corestandards.org (US-S02). All 73 number, algebra and functions rows were also cross-checked against the 2010 inBloom CSV (US-S03). No row is `T1-via-search` or `model-knowledge-unverified` for its wording.
2. **One known version difference.** For F-TF.C.8, the 2010 CSV mirrors (US-S03, US-S22) end "use it to calculate trigonometric ratios". The web edition (US-S02, US-S04) ends "use it to find sin(θ), cos(θ), or tan(θ) given sin(θ), cos(θ), or tan(θ) and the quadrant of the angle". The CSV uses the web edition.
3. **Text normalisation.** Mirrors flatten superscripts. We wrote them with a caret, for example x^2, 5^(1/3) and ab^(ct). We also rejoined line-break artefacts ("half- plane"), dropped HTML italics, and turned one footnote marker (8.F.A.1) into a bracketed note. The ★ character is kept only where the source line shows it. The `modeling_star` column is the field to filter on.
4. **Course placement rests on a secondary transcription** of Appendix A (US-S06) plus our memory. It should be checked against the official Appendix A PDF. G-GMD.A.2 is marked `unclear`: the coordinator listed it as commonly taught in Geometry, but US-S06 places it only in the fourth course.
5. **Modeling star on Statistics.** This rests on a search extract of the 2012 Progressions draft (US-S08), not the final standards document.
6. **Cluster headings.** One cluster heading, G-C.B "Find arc lengths and areas of sectors of circles", was not seen in a mirror fragment and comes from memory. All other cluster headings were seen.
7. **Grade-placement statistics** are dated (2005 transcript study). No current national figure was found for the share of students taking Geometry in grade 10.
8. **Scope exclusions.** We excluded the (+) standards outside Geometry and trigonometry:
   - N-CN.3 to 6, N-CN.8 and 9, and all of N-VM;
   - A-APR.5 and 7, A-REI.8 and 9;
   - F-IF.7d, F-BF.1c, F-BF.4b to 4d, F-BF.5;
   - F-TF.3, 4, 6, 7 and 9 (US-S06 puts F-TF.3 and 4 in the fourth course);
   - G-GPE.3;
   - S-CP.8 and 9 (inside Appendix A Geometry per US-S06, but not requested);
   - all of S-MD.

   We also left out 8.EE.A (exponents and roots), which was outside the requested prerequisite list.
9. **UK comparison not researched.** US grade 10 students are mostly 15 to 16 years old, roughly UK Year 11 (GCSE year). Content alignment with GCSE was not part of this task.
