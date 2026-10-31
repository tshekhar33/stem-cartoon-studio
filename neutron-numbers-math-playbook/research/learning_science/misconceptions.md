# Common student misconceptions, by topic (sourced)

Status: v1.0, for review. Compiled 2026-10-31 by the Learning-Science Researcher role. Source IDs (MC-xxx, LS-xxx) refer to `../source_register/learning_sources.csv`.

## How to use this file

Each entry gives:
- the **misconception** (what students write, say or believe);
- the **correct idea**;
- the **sources**, with a verification tag;
- an **evidence-quality** rating;
- a **refutation hook**: a counterexample or picture that a refutation Short can open with (template in `learning_science.md` §7).

Evidence quality for the misconception (how well documented it is that students hold it):
- **A:** documented in several peer-reviewed empirical studies, or one large-sample research programme (for example CSMS, or the Melbourne decimals project).
- **B:** documented in at least one peer-reviewed study or recognised research review, but prevalence and age range are uncertain.
- **C:** documented mainly in practitioner sources, examiner reports, teaching resources, small local studies, or model knowledge. Plausible and widely reported by teachers, but not well researched.

Verification tags, as in `learning_science.md`:
- **[verified]:** the citation was confirmed by web search this session.
- **[partly verified]:** the source exists, but some details come from citing papers or memory.
- **[model-knowledge-unverified]:** not confirmed.

Cross-cutting caveats:
1. "Misconception" is a contested term. Some errors are slips or gaps in knowledge, not stable alternative conceptions (Taber, blog commentary [MC-073; C]; Lucariello 2015 [MC-005]). The refutation template works best on **confidently held** ideas (hypercorrection, `learning_science.md` §4.4).
2. Most of this research comes from the UK, US, Australia, Israel and Europe. **No India- or NCERT-specific misconception studies were searched or confirmed.** Treat the NCERT mapping as an assumption that the same errors recur, and check it against CBSE examiner feedback before relying on it.
3. Prevalence figures are only given where a search extract showed them.

### General and cross-topic resources

- **CSMS (Concepts in Secondary Mathematics and Science), 1975–79.** Hart (ed.), *Children's Understanding of Mathematics: 11–16* (John Murray, 1981) [partly verified; MC-001]. About 3,500 English pupils were tested and interviewed (secondary report). The algebra chapter by Küchemann (1981) [partly verified; MC-002] gives six interpretations of letters (e.g. letter evaluated, letter as object), plus levels of understanding that later studies found robust.
- **Ryan & Williams (2007),** *Children's Mathematics 4–15: Learning from Errors and Misconceptions*, Open University Press, ISBN 9780335220427 [verified; MC-003]. It argues that errors are usually reasoned, not random, and includes appendices of common errors across number, shape, algebra and data.
- **EEF (2017),** *Improving Mathematics in Key Stages 2 and 3* [verified via EEF pages; MC-004]. Recommendation 1 says knowing common misconceptions helps teachers plan to address errors before they arise, and that misconceptions should be "uncovered and addressed rather than side-stepped". Its examples include "multiplication always makes bigger" and 1/8 + 1/2 = 2/10. Whether there is a later revision was not checked.
- **Lucariello (2015),** APA, "How do I get my students over their alternative conceptions (misconceptions) for learning?" [verified; MC-005]. Misconceptions are normal and resistant, and students are usually unaware that they are wrong. Strategies: elicit prior ideas, bridge from correct ideas, create cognitive conflict, use self-explanation, and do not rely solely on lectures.
- **Swan (2001),** "Dealing with misconceptions in mathematics", in Gates (ed.), *Issues in Mathematics Teaching*, RoutledgeFalmer, 147–165 [citation verified; content not seen; MC-006]. Swan's earlier conflict-teaching work (1983) is cited as effective for correcting misconceptions (secondary).
- **NCETM:** the Secondary Mastery Professional Development materials (2019) include a "common misconceptions" section [existence verified via NCETM podcast; content not reviewed; MC-007].
- **Booth, Barbieri, Eyer & Paré-Blagoev (2014),** "Persistent and pernicious errors in algebraic problem solving", *Journal of Problem Solving* 7(1), doi:10.7771/1932-6246.1161 [verified; MC-008]. Algebra I error categories: variables, negative sign, equality/inequality, operations, fractions, mathematical properties.

---

## 1. Algebra

### 1.1 (a + b)² = a² + b² ("freshman's dream"), and other over-linearisation

- **Misconception:** Students "distribute" a power, root or function over a sum: (a+b)² = a² + b², √(a+b) = √a + √b, 1/(a+b) = 1/a + 1/b, sin(A+B) = sin A + sin B.
- **Correct idea:** (a+b)² = a² + 2ab + b². Most functions are not linear, so f(a+b) ≠ f(a) + f(b) in general.
- **Sources:**
  - Matz (1982), "Towards a process model for (high) school algebra errors", in Sleeman & Brown (eds.), *Intelligent Tutoring Systems*, Academic Press, 25–50 [partly verified; MC-013]. Errors come from applying the "linearity" and "generalisation" extrapolation techniques beyond their range.
  - Van Dooren, De Bock, Janssens & Verschaffel (2008), "The linear imperative: An inventory and conceptual analysis of students' overuse of linearity", *JRME* 39(3), 311–342 [verified; MC-014]. De Bock, Van Dooren, Janssens & Verschaffel (2007), *The Illusion of Linearity*, Springer [verified; MC-015].
  - Booth et al. (2014): the "operations" and "mathematical properties" error categories [MC-008].
- **Evidence quality:** **A** for over-linearisation as a phenomenon. The specific (a+b)² prevalence is **B** (no prevalence figure was confirmed).
- **Refutation hook:** a = 2, b = 3: (2+3)² = 25, but 4 + 9 = 13. Then the area picture: a square of side a+b holds an a² square, a b² square, and **two** ab rectangles. This is a strong visual-proof candidate; use letters and morph a and b (`learning_science.md` §9).

### 1.2 Illegal cancelling

- **Misconception:** (x + 3)/3 = x + 1 or x; (x² + y)/x = x + y; crossing out terms rather than factors.
- **Correct idea:** You can cancel only **common factors** of the whole numerator and the whole denominator.
- **Sources:** Matz (1982) [MC-013]. A Singapore (NIE) study based on Matz's error list found distributive, cancellation and associative errors the most common [partly verified; MC-016]. Booth et al. (2014), the "fractions" and "operations" categories [MC-008].
- **Evidence quality:** **B**.
- **Refutation hook:** substitute x = 3: (3 + 3)/3 = 2, but "x + 1" gives 4. Show the fraction bar as a bracket around the whole numerator.

### 1.3 The equals sign as "do something" (the operational view)

- **Misconception:** "=" means "write the answer next". So 8 + 4 = __ + 5 gets 12 (or 17), and 2x + 3 = x + 7 seems to have no "answer slot".
- **Correct idea:** "=" states that both sides have the same value (a relation of equivalence).
- **Sources:**
  - Kieran (1981), "Concepts associated with the equality symbol", *Educational Studies in Mathematics* 12, 317–326, doi:10.1007/BF00311062 [verified; MC-012]. The operator view persists through elementary school into junior high.
  - Knuth, Stephens, McNeil & Alibali (2006), *JRME* 37(4), 297–312 [verified; MC-010]. Of 177 middle-school students, many lacked a relational understanding, and that understanding predicted equation-solving even after controlling for mathematics achievement.
  - Alibali, Knuth, Hattikudur, McNeil & Stephens (2007), *Mathematical Thinking and Learning* 9(3), 221–247 [verified; MC-011].
- **Evidence quality:** **A**.
- **Refutation hook:** a balance scale: "8 + 4 = □ + 5". Ask what keeps the scale level, then show 12 tipping it.

### 1.4 Letters as objects or labels; the variable as one fixed unknown

- **Misconception:** "a" stands for "apples". Letters can be ignored. 3a + 2b becomes "5ab". x + y + z = x + p + z can never be true because the letters differ. A letter takes only one value.
- **Correct idea:** A letter stands for a **number**, often a varying one. Different letters *may* take the same value.
- **Sources:**
  - Küchemann (1981), in CSMS [MC-002]: letter evaluated, letter ignored, letter as object, specific unknown, generalised number, variable.
  - Lucariello, Tine & Ganley (2014), "A formative assessment of students' algebraic variable misconceptions", *Journal of Mathematical Behavior* 33, 30–41, doi:10.1016/j.jmathb.2013.09.001 [verified; MC-009]. This is a 9-item diagnostic for "variable ignored", "variable as label/object" and "specific unknown".
  - Booth et al. (2014), the "variables" category [MC-008].
- **Evidence quality:** **A**.
- **Refutation hook:** "If 6a means 6 apples, what does a mean in 6a = 18?" Show a as a box holding a number.

### 1.5 Negatives and the minus sign

- **Misconception:** −x is always negative. −3² = 9. Subtracting a negative "makes it smaller". The minus sign is read only as "subtract", missing that it can also mean "negative of" or "opposite". Signs get dropped when terms move across the "=".
- **Correct idea:** The minus sign has unary (a negative number), binary (subtraction) and symmetric (the opposite of) meanings. Algebraic success goes with flexibility between them.
- **Sources:** Vlassis (2004), "Making sense of the minus sign or becoming flexible in 'negativity'", *Learning and Instruction* 14(5), 469–484, doi:10.1016/j.learninstruc.2004.06.012 [verified; MC-017]. Booth et al. (2014), the "negative sign" category, one of the persistent Algebra I errors [MC-008].
- **Evidence quality:** **A** for difficulty with the meanings of the minus sign. **B** for the specific forms "−x is negative" and "−3² = 9" (prevalence not confirmed).
- **Refutation hook:** x = −5, so −x = 5. On a number line, "−" is a reflection about 0.

### 1.6 Fractions: whole-number bias

- **Misconception:**
  - 1/8 + 1/2 = 2/10 (adding numerators and denominators).
  - A bigger denominator means a bigger fraction.
  - Multiplying always makes bigger, and dividing always makes smaller.
- **Correct idea:** A fraction is one number, a magnitude on the number line. Multiplying by a number between 0 and 1 makes a positive number smaller.
- **Sources:**
  - Ni & Zhou (2005), "Teaching and learning fraction and rational numbers: The origins and implications of whole number bias", *Educational Psychologist* 40(1), 27–52, doi:10.1207/s15326985ep4001_3 [verified; MC-018]. Coined the term "whole number bias".
  - Siegler & Lortie-Forgues (2015), "Conceptual knowledge of fraction arithmetic", *Journal of Educational Psychology*, doi:10.1037/edu0000025 [verified; MC-019]. Correct procedures often coexist with poor conceptual understanding of fraction arithmetic.
  - Fischbein, Deri, Nello & Marino (1985), *JRME* 16(1), 3–17 [verified; MC-020]. Implicit models: multiplication as repeated addition, which links to "multiplication makes bigger".
  - EEF (2017) [MC-004], with the 1/8 + 1/2 = 2/10 example.
- **Evidence quality:** **A**.
- **Refutation hook:** "1/2 + 1/2 = 2/4?" So half a pizza plus half a pizza is half a pizza? Then 8 × 0.5 = 4.

### 1.7 Linear graphs: slope

- **Misconception:**
  - **Slope–height confusion:** the higher line is steeper, or the "faster" object.
  - **Graph as picture:** a distance–time graph is a map of the route, a hill is a hill.
  - Slope = run/rise.
  - A steeper negative line has a "bigger" slope.
  - Students read single points rather than rates over an interval.
- **Correct idea:** Slope is the rate of change, Δy/Δx. It is a property of the whole line, independent of the line's height, and its sign gives direction.
- **Sources:**
  - Clement (1989), "The concept of variation and misconceptions in Cartesian graphing", *Focus on Learning Problems in Mathematics* 11(1–2), 77–87 [verified; MC-021]. Graph-as-picture plus slope/height confusions. A 1985 Clement study reports about half of students judged the wrong object faster where distance–time lines crossed (secondary).
  - Leinhardt, Zaslavsky & Stein (1990), "Functions, graphs, and graphing", *Review of Educational Research* 60(1), 1–64, doi:10.3102/00346543060001001 [verified; MC-022].
  - Planinić, Milin-Šipuš, Katić, Ivanjek & Sušac (2012), *International Journal of Science and Mathematics Education* 10, 1393–1414 [verified; MC-023]. Of 114 Croatian high-school students, slope/height confusion appeared in both mathematics and physics contexts, more often in physics.
- **Evidence quality:** **A**.
- **Refutation hook:** two parallel lines at different heights have the same slope. Slide a slope triangle along both and show that it does not change.

## 2. Quadratics

- **2.1 Weak procedural and conceptual command after instruction.** Vaiyavutjamai & Clements (2006), "Effects of classroom instruction on students' understanding of quadratic equations", *Mathematics Education Research Journal* 18, 47–77 [verified; MC-024]. Most learners left the lessons without procedural or conceptual command of solving elementary quadratic equations (secondary summary). **Evidence: B.**
- **2.2 Misusing the zero-product property.**
  - **Misconception:** from (x−2)(x−3) = 6 conclude x − 2 = 6 or x − 3 = 6. Or fail to use the zero-product property when it is needed.
  - **Correct idea:** A·B = 0 ⇒ A = 0 or B = 0 holds **only for 0**, not for any other right-hand side.
  - **Sources:** Ochoviet & Oktaç, "If A·B = 0 then A = 0 or B = 0?", *The Mathematics Enthusiast* 6(1) [verified; year not captured; MC-025]. Students often did not apply the property even after being taught it, and extended it to settings where it does not hold.
  - **Evidence quality:** **B**.
  - **Refutation hook:** 2 × 3 = 6, but neither factor is 6.
- **2.3 Dividing both sides by x (losing the root x = 0).**
  - **Misconception:** x² = 5x ⇒ x = 5 only.
  - **Correct idea:** Factorise: x(x − 5) = 0 gives x = 0 or x = 5. You cannot divide by an expression that might be 0.
  - **Sources:** teacher curriculum resource only [MC-028]. No research study measuring this error was found.
  - **Evidence quality:** **C**.
- **2.4 Not putting the equation in standard form first; discarding negative roots.** Baybayon & Lapinid (2024), "Students' common errors in quadratic equations", *Infinity* (DOAJ) [verified; small qualitative study; MC-026]. **Evidence: C/B.**
- **2.5 Factorising depends on fluent multiplication facts.** Kotsopoulos (2007), "Unravelling student challenges with quadratics: A cognitive approach", *Australian Mathematics Teacher* 63(2), 19–24 [verified; MC-027]. This is a practitioner article. **Evidence: C.**
- **2.6 "The vertex is at (h, k) for y = (x + h)² + k".** This is a sign error on horizontal shifts. Teachers report it widely, but **no research source was confirmed** [model-knowledge-unverified]. **Evidence: C.**
  - **Refutation hook:** y = (x − 3)², with x = 3 gives 0, so the vertex is at x = +3.

## 3. Functions and graphs

- **3.1 A function must be a single formula, or must look "nice".** Students' concept images (prototypes: a formula, a smooth graph) override the definition. Piecewise rules, constants and graphs without formulas are rejected. Vinner & Dreyfus (1989), "Images and definitions for the concept of function", *JRME* 20(4), 356–366, doi:10.2307/749441 [verified; MC-029]. Tall & Vinner (1981) give the concept image / concept definition framework [MC-064]. **Evidence: A.**
  - **Refutation hook:** y = 5 is a function: every x gets one output. A circle is not a function of x.
- **3.2 A procedural rather than covariational view.** Students treat a function as a calculation to perform, not a relation between quantities that vary together. Carlson (1998), "A cross-sectional investigation of the development of the function concept", *Research in Collegiate Mathematics Education III*, CBMS Issues 7, 114–162 [verified; MC-030]. Most of this evidence is from undergraduates. **Evidence: B.**
- **3.3 Notation: f(x + 1) read as f(x) + 1 or f·(x+1); f(x) read as "f times x".** Sajka (2003), "A secondary school student's understanding of the concept of function: A case study", *Educational Studies in Mathematics* 53(3), 229–254, doi:10.1023/A:1026033415747 [verified; MC-031]. This is a case study of one 16-year-old's difficulties with symbols and the dual nature of function. The specific f(x+1) example was **not confirmed** in the extract. Over-linearisation f(a+b) = f(a) + f(b) is covered by Van Dooren et al. (2008) [MC-014]. **Evidence: B.**
- **3.4 The graph as a literal picture.** Students read a speed–time graph as a road, or a graph of a hill as the hill. Leinhardt et al. (1990) [MC-022]; Clement (1989) [MC-021]. **Evidence: A.**
- **3.5 Transformations move "the wrong way".** y = f(x − 2) is read as a shift left, and y = 2f(x) is confused with f(2x). Teachers report this widely, but **no research source was confirmed** in this session [model-knowledge-unverified]. **Evidence: C.**

## 4. Geometry

- **4.1 Angle size depends on the length of the arms, or on the size of the drawn arc.**
  - Mitchelmore & White (1996), MERGA proceedings, 144 Year 2 students [verified; MC-032].
  - Reviews cite Clements (2003), Mitchelmore (1998) and Stavy & Tirosh (2000) for "longer arms, bigger angle" (secondary).
  - The research is mostly primary-age. Persistence into secondary school is reported, but its prevalence was not confirmed.
  - **Evidence:** **B**.
  - **Refutation hook:** draw the same 40° angle with short arms and with very long arms; a protractor reads 40° on both. Then rotate it, because orientation is another common confusion.
- **4.2 Area and perimeter move together ("more A, more B"; "same A, same B").** Students believe a larger perimeter means a larger area, or that equal perimeters mean equal areas.
  - Tirosh & Stavy (1999), "Intuitive rules: A way to explain and predict students' reasoning", *Educational Studies in Mathematics* 38, 51–66, doi:10.1023/A:1003436313032 [verified; MC-033].
  - Van Dooren, De Bock, Weyers & Verschaffel (2004), *ESM* 56, 179–207, a critical analysis of the predictive power of the intuitive rules [partly verified; MC-034].
  - A Turkish study of 134 seventh-graders found area and perimeter understanding mostly superficial [partly verified; MC-035].
  - **Evidence:** **A**.
  - **Refutation hook:** a 4×4 square and a 2×8 rectangle both have area 16, but perimeters of 16 and 20. Or fix the perimeter at 20 and animate the rectangle's sides: the area changes from 9 (1×9) to 25 (5×5).
- **4.3 Similarity reasoned additively; "similar" read as "looks alike".** Students enlarge by *adding* the same amount to every side rather than *multiplying*. They judge similarity by eye. They assume similar figures have equal sides, or confuse similarity with congruence.
  - Hart (1984), *Ratio: Children's Strategies and Errors*, NFER-Nelson [verified; MC-036]. The additive strategy is classic. A citing source reports that fewer than 42% of grade-7 students solved simple enlargement problems, with the additive strategy the commonest error (secondary).
  - Misailidou & Williams (2003), *Research in Mathematics Education* 5(1), 215–247, a scale of additive tendency [verified; MC-039].
  - Simsek, Hoyles & Clark-Wilson (ICME-14): students attend to differences rather than ratios [partly verified; MC-037].
  - Cox (2013), strategies for scaling figures (additive, visual, unitising, functional) [partly verified; MC-038].
  - **Evidence quality:** **A** for additive reasoning in enlargement. **C** for confusing similarity with congruence as a separately researched error.
  - **Refutation hook:** "add 2 cm to every side" of a 2×6 rectangle gives 4×8. The ratio of sides changes from 1:3 to 1:2, so the shape is no longer similar.
- **4.4 Scaling area and volume linearly.** If lengths are multiplied by k, students think the area is also multiplied by k, not k². This is the illusion of linearity: De Bock, Van Dooren et al. (2007) [MC-015]; Van Dooren et al. (2008) [MC-014]. **Evidence: A.**
  - **Refutation hook:** double a square's side and four of the original squares fit inside.
- **4.5 Prototype figures.** A "right triangle" must have its right angle at the bottom. An upside-down square is a "diamond", not a square. Altitudes always fall inside the triangle. Hershkowitz (1989), "Visualization in geometry: two sides of the coin", *Focus on Learning Problems in Mathematics* 11(1), 61–76 [verified citation; prototype content via later Hershkowitz work, not confirmed in the extract; MC-040]. **Evidence: B.** For Shorts: rotate diagrams and vary their proportions on purpose.
- **4.6 Circle theorems.**
  - **Misconception:** treating any quadrilateral drawn in a circle as cyclic, or inventing a cyclic quadrilateral without justification. Misapplying the angle-at-the-centre theorem when the angles do not subtend the same arc, or when the centre is outside the angle. Omitting the reasons ("opposite angles of a cyclic quadrilateral are supplementary").
  - **Sources:**
    - Arnaud (2013), University of Malta thesis [verified; MC-041]. 90 Form 4 students relied on procedure over concept.
    - Küchemann & Hoyles (2006), BSRLM Proceedings 26(1) [verified; MC-042]. Two pupils struggled with the cyclic-quadrilateral step of GCSE items.
    - GCSE examiner reports (school-hosted copies): "assumed a quadrilateral was cyclic without proof"; the angle-at-centre theorem "universally misapplied" by one candidate group [C; MC-043].
  - **Evidence quality:** **C** (thin research base; examiner evidence).
  - **Refutation hook:** draw a quadrilateral with three vertices on the circle and one inside, measure the opposite angles (they do not sum to 180°), then snap the fourth vertex onto the circle.
- **4.7 Pythagoras on any triangle; the converse misunderstood.**
  - **Misconception:** a² + b² = c² is applied to non-right triangles. "Hypotenuse" is taken to mean the longest side of *any* triangle. Students don't see that the converse lets you *test* for a right angle. Some believe the converse only works with whole-number sides.
  - **Correct idea:** For a triangle with longest side c: a² + b² = c² ⇔ right angle; a² + b² > c² ⇔ acute; a² + b² < c² ⇔ obtuse.
  - **Sources:** an Indonesian Grade VIII textbook analysis [C; MC-044]; teacher CPD material (epistem.ie) on the theorem–converse link [C; MC-045]. No rigorous peer-reviewed study was found.
  - **Evidence quality:** **C**.
  - **Refutation hook:** a 4, 5, 6 triangle: 16 + 25 = 41 ≠ 36. It is acute. Animate the angle opening and watch c² overtake a² + b² exactly at 90°.

## 5. Trigonometry

- **5.1 Trig ratios depend on the size of the triangle.**
  - **Misconception:** a bigger right triangle with a 30° angle has a bigger sin 30°. Equivalently, students do not connect sine with similar triangles.
  - **Correct idea:** For a fixed angle, all right triangles are similar, so the ratios are fixed.
  - **Sources:** no research study directly measuring this belief was found. Indirect evidence comes from Weber (2005) [MC-046]: undergraduates' understanding was procedural, and they had difficulty constructing triangles or circles to reason about values. Teaching resources address it directly: a Hong Kong EDB exemplar and GeoGebra "resize the triangle" activities [C; MC-050].
  - **Evidence quality:** **C** for the specific belief. **B** for the underlying procedural, disconnected understanding.
  - **Refutation hook:** drag a right triangle with a 30° angle from tiny to huge while a live readout of opposite/hypotenuse stays at 0.5000. This is a textbook case of animation doing conceptual work (`learning_science.md` §3).
- **5.2 Weak links between triangle trig and the unit circle; sine and cosine values or positions confused.** Weber (2005), "Students' understanding of trigonometric functions", *Mathematics Education Research Journal* 17(3), 91–112 [verified; MC-046]. Gür (2009), "Trigonometry learning", *New Horizons in Education* 57(1) [verified; MC-049]: 140 Turkish Grade-10 students showed errors with sine/cosine values and positions, misuse of equations, and misread definitions. **Evidence: B.**
- **5.3 Degrees vs radians.**
  - **Misconception:** a radian is "a kind of degree". π *means* 180° (rather than π radians = 180°). Trig functions of a plain real number such as sin 2 make no sense. Calculators get left in the wrong mode.
  - **Correct idea:** A radian measures an angle by the arc length in units of the radius. Trig functions take real-number inputs.
  - **Sources:**
    - Akkoç (2008), "Pre-service mathematics teachers' concept images of radian", *IJMEST* 39(7), 857–878, doi:10.1080/00207390802054458 [verified; MC-047]. Their images of radian were dominated by degree. They were reluctant to accept real-number inputs, and held two separate images of π (as an angle and as an irrational number).
    - Moore (2013), "Making sense by measuring arcs", *Educational Studies in Mathematics* 83(2), 225–245, doi:10.1007/s10649-012-9450-6 [verified; MC-048]. Arc-measurement reasoning supports coherent angle measure.
  - **Evidence quality:** **B**. The samples are pre-service teachers and undergraduates, not secondary students. The calculator-mode error is **C**.
  - **Refutation hook:** wrap the radius around the circle. One radius of arc is 1 radian (≈57.3°), and about 3.14 radii take you halfway round.

## 6. Probability and statistics

- **6.1 The gambler's fallacy (negative recency).** "After five heads, tails is due."
  - Tversky & Kahneman (1974), "Judgment under uncertainty: Heuristics and biases", *Science* 185, 1124–1131 [verified; MC-051]. Chance is wrongly treated as "a self-correcting process"; deviations are diluted, not corrected.
  - Tversky & Kahneman (1971), "Belief in the law of small numbers", *Psychological Bulletin* 76(2), 105–110, doi:10.1037/h0031322 [verified; MC-052]. Small samples are expected to be representative.
  - Fischbein & Schnarch (1997), *JRME* 28(1), 96–105 [verified; MC-053]. Across grades 5–11 and prospective teachers, representativeness and negative-recency errors **declined** with age, while some other misconceptions **grew**.
  - **Evidence quality:** **A**.
  - **Refutation hook:** the coin has no memory. Animate 10,000 simulated flips and show that P(tails | five heads) ≈ 0.5.
- **6.2 Representativeness: "HHHHH is less likely than HTHHT".** Kahneman & Tversky's representativeness heuristic [MC-051]; Fischbein & Schnarch (1997) [MC-053]. **Evidence: A.**
  - **Refutation hook:** each specific sequence of 5 flips has probability 1/32.
- **6.3 The equiprobability bias.** "It's chance, so all outcomes are equally likely": for example, a sum of 7 and a sum of 12 with two dice. Lecoutre (1992), "Cognitive models and problem spaces in 'purely random' situations", *Educational Studies in Mathematics* 23, 557–568, doi:10.1007/BF00540060 [verified; MC-054]. Observed in over 1,000 students with varying probability backgrounds. **Evidence: A.**
  - **Refutation hook:** a 6×6 grid of dice outcomes, with 6 cells for 7 and 1 cell for 12.
- **6.4 Conditional probability.**
  - **Misconception:** confusing P(A|B) with P(B|A) (the transposed conditional, the root of base-rate errors). The **time-axis fallacy**: thinking that a later event cannot condition an earlier one (the "Falk phenomenon"). Confusing conditional with joint probability.
  - **Sources:** Falk (1986), "Conditional probabilities: Insights and difficulties", ICOTS-2 Proceedings [verified; MC-055]. Díaz & Batanero, ICME-11 paper on conditional-probability biases [verified existence; MC-056].
  - **Evidence quality:** **A** for transposition. **B** for the time-axis fallacy.
  - **Refutation hook:** "Most basketball players are tall. Are most tall people basketball players?" Then a 2×2 frequency grid (natural frequencies), e.g. a medical test.
- **6.5 Independence misused or confused with mutually exclusive.**
  - **Misconception:** "Independent means they can't both happen." Multiplying probabilities for events that are not independent. Assuming real-world events are independent without justification.
  - **Correct idea:** Mutually exclusive means P(A and B) = 0. Independent means P(A and B) = P(A)·P(B). Two events with non-zero probability **cannot be both**.
  - **Sources:** Kelly & Zwiers (1986), "Mutually exclusive and independence: Unraveling basic misconceptions in probability theory", ICOTS-2 [verified; MC-057]. Kataoka et al., ICOTS-8 (2010): students and teachers held misconceptions about independence and conditional probability after instruction [partly verified; MC-058].
  - **Evidence quality:** **B**.
  - **Refutation hook:** one die: "even" and "odd" are mutually exclusive, and therefore *dependent* (knowing one tells you the other is impossible).
- **6.6 Mean vs median, and the mean as a computation only.**
  - **Misconception:** treating the "average" only as an algorithm (add up and divide). Ignoring weights. Not seeing the mean as a balance point or a representative value. Choosing the mean for skewed data (incomes, house prices) where the median represents better.
  - **Sources:**
    - Mokros & Russell (1995), "Children's concepts of average and representativeness", *JRME* 26(1), 20–39 [verified; MC-059]. Grades 4–8; five constructions of average, from "mode" and "algorithm" to "balance point".
    - Pollatsek, Lima & Well (1981), "Concept or computation: Students' understanding of the mean", *Educational Studies in Mathematics* 12, 191–204, doi:10.1007/BF00305621 [verified; MC-060]. Many college students could not compute weighted means.
  - **Evidence quality:** **A** for the mean as algorithm only. **C** for the specific mean-vs-median choice with skewed data (no study confirmed in this session).
  - **Refutation hook:** ten people earn £30k; one more earns £3m. The mean jumps to about £300k, while the median stays at £30k. Animate the balance point being dragged by the outlier.

## 7. Number

- **7.1 Decimals: "longer is larger", "shorter is larger".**
  - **Misconception:** 0.125 > 0.4 because 125 > 4 (longer is larger). 0.4 > 0.45 because tenths beat hundredths (shorter is larger). Some students get answers right with faulty rules ("apparent experts").
  - **Sources:**
    - Steinle & Stacey (2004), MERGA, the Melbourne decimals project [verified; MC-061]. 3,204 students in Years 4–10 at 12 Victorian schools. Longer-is-larger affected about 40% in Year 5, falling to about 5% by Year 10. Shorter-is-larger affected about 10% in every year from 5 to 10 and tended to recur (secondary summary of their data).
    - Resnick et al. (1989), "Conceptual bases of arithmetic errors: The case of decimal fractions", *JRME* 20(1), 8–27 [verified; MC-062].
    - Adams et al. (2014): erroneous-example instruction on decimals improved delayed learning [LS-074].
  - **Evidence quality:** **A**.
  - **Refutation hook:** place 0.4, 0.45 and 0.125 on a zoomable number line.
- **7.2 0.999… < 1.**
  - **Misconception:** 0.999… is "just below 1", never quite reaches it, or is 1 minus an infinitely small amount. The recurring decimal is seen as a *process* that keeps approaching, not as a *number*.
  - **Correct idea:** 0.999… = 1. There is no real number between them.
  - **Sources:**
    - Tall & Schwarzenberger (1978), "Conflicts in the learning of real numbers and limits", *Mathematics Teaching* 82, 44–49 [verified; MC-063]. Students' reasons involve a dynamic, never-arriving view.
    - Tall & Vinner (1981), *ESM* 12, 151–169, doi:10.1007/BF00305619 [verified; MC-064]. The concept image framework for limits.
    - Weller, Arnon & Dubinsky (2009), *Canadian Journal of Science, Mathematics and Technology Education* 9(1), 5–28, doi:10.1080/14926150902817381 [verified; MC-065]. Preservice teachers; an APOS-based unit (77 students) outperformed traditional instruction (127 students).
    - Dubinsky, Arnon & Weller (2013), *CJSMTE* 13(3), 232–258 [verified; MC-066].
    - Ely (2010), "Nonstandard student conceptions about infinitesimals", *JRME* 41(2), 117–146 [verified; MC-067]. Some students hold coherent "infinitesimal" conceptions, so they are not simply confused.
  - **Evidence quality:** **A** that the belief is widespread and resistant. No prevalence percentage was confirmed.
  - **Refutation hook:** "If they're different, name a number between them." Then 1/3 = 0.333…, so 3 × (1/3) = 0.999… = 1. Be careful: the "10x − x" algebra trick convinces some viewers but is not a proof without the limit definition. State the status honestly (`learning_science.md` §9).
- **7.3 Irrational numbers.**
  - **Misconception:** "irrational" means "has an infinite decimal" (forgetting that 1/3 = 0.333… is rational). A long decimal on a calculator "proves" irrationality. 22/7 = π. Rational, irrational and real cannot be correctly classified. √2 is "not a real number" or "not exact".
  - **Sources:**
    - Fischbein, Jehiam & Cohen (1995), "The concept of irrational numbers in high-school students and prospective teachers", *ESM* 29, 29–44, doi:10.1007/BF01273899 [verified; MC-068]. 62 Grade 9–10 students and 29 prospective teachers. Many could not classify numbers or define the concepts, though few showed deep intuitive obstacles.
    - Zazkis & Sirotic (2004), PME-28 vol. 4, 497–504 [verified; MC-069]. Preservice secondary teachers did not use the transparent fraction form 53/83 to decide rationality. They relied on calculators and confused irrationality with infinite decimals.
  - **Evidence quality:** **B** (small samples).
  - **Refutation hook:** 53/83 on a calculator shows 0.63855421…, which "looks random" but is a fraction, so it is rational. Contrast the never-repeating √2.
- **7.4 Percentages.**
  - **Misconception:** percentage changes are reversible: +10% then −10% returns to the start. For a reverse percentage, adding 10% of the *final* amount to recover the original. Percentage-point change is confused with percent change. A percent is treated as an absolute amount, with the reference quantity ignored.
  - **Correct idea:** A percent is always "of" some base. Successive changes multiply: 1.1 × 0.9 = 0.99.
  - **Sources:**
    - Parker & Leinhardt (1995), "Percent: A privileged proportion", *Review of Educational Research* 65(4), 421–481, doi:10.3102/00346543065004421 [verified; MC-070]. A review of why percent is hard to learn.
    - A Greek study of 100 primary-education undergraduates had marked difficulty with successive increases and decreases, because the reference quantity changes [partly verified; authors not captured; MC-071].
    - STEM Learning and Mr Barton Maths teaching resources describe the "reversible percentage" misconception [C; MC-072].
  - **Evidence quality:** **B** for general difficulty with percent. **C** for the specific "reversible change" prevalence.
  - **Refutation hook:** £100, +50%, then −50% leaves £75, not £100. Use a bar model where the second 50% is taken from a longer bar.

## 8. Shortlist for the first refutation Shorts

These are chosen for **strong evidence that the misconception exists (A)**, a **high-confidence wrong answer** (good for hypercorrection), and a **clean visual counterexample**:

1. (a+b)² ≠ a² + b²: the area picture (1.1).
2. "=" means equivalence: the balance (1.3).
3. Slope ≠ height: parallel lines and a sliding slope triangle (1.7).
4. Area and perimeter don't move together: a fixed-perimeter rectangle morph (4.2).
5. Doubling lengths quadruples area (4.4).
6. 0.4 vs 0.45 vs 0.125 on a zoomable number line (7.1).
7. 0.999… = 1 (7.2), with the status of the argument stated honestly.
8. The gambler's fallacy, using a simulation (6.1).
9. Sum of two dice: the equiprobability bias (6.3).
10. P(A|B) ≠ P(B|A): natural-frequency grid (6.4).

Trig ratio size-independence (5.1) is a superb *visual*, but it rests on **C** evidence that students actually hold the belief. Pilot it with a comment poll before making it a series pillar.

## Gaps and next steps

- No India- or CBSE-specific misconception sources were reviewed. Suggested next search: CBSE board examiner reports or NCERT exemplar "common errors" notes.
- Circle theorems, Pythagoras' converse, the vertex sign error and the mean-vs-median choice rely on C-level sources. Comment polls on pilot Shorts could provide the channel's own evidence (`analytics/experiments/`).
- Primary texts that were not opened (verify before quoting numbers): Hart 1981, Küchemann 1981, Matz 1982, Swan 2001, Hershkowitz 1989.
