"""Unified concept atlas: the editable source. build_atlas.py turns it into curriculum_matrix.csv,
01_CURRICULUM_ATLAS.md, 06_PRIORITIZED_CONCEPT_BACKLOG.csv and the ranked report.

Each record is one atomic, independently teachable micro-concept. Field meanings:

  id    Permanent ID, DOMAIN-SUB-SLUG. Never reuse or renumber an ID; retire it instead.
  dom   Domain: NUM, ALG, FUN (functions, graphs, coordinates), RAT (ratio, proportion, rates), GEO, MEN (measure:
        area, volume, surface), TRG, STA, PRB.
  core  The precise mathematical idea.
  micro The smallest teachable insight: what one Short delivers.
  us    CCSS codes. The 'traditional pathway' course is derived from the code in build_atlas.py.
  uk    DfE GCSE subject-content references (DFE-00233-2013). Tier comes from the UK research CSV.
  nc    NCERT Class 10 (rationalised) section numbers; [] if not in the Class 10 book.
  pre   Prerequisite concept IDs.
  misc  The core misconception. Sources are in research/learning_science/misconceptions.md where available.
  vis   The best candidate visual object (the compression mechanic).
  proof The proof, or a reference to a standard proof.
  vd    Visual / production difficulty, 1 (easy) to 5 (hard).
  pay   The learning payoff: what the viewer can understand or do afterwards.
  title A working title.
  hook  A candidate hook (frame 0 plus first line). Pilots develop three.
  dur   Estimated Short length in seconds (0 = long-form or multi-part).
  s     Scores 1-5 for: curiosity/hook, visual compression, learning value, US/UK relevance, accuracy in a Short,
        feasibility, series potential (weights 20/25/20/15/10/5/5).
  fam   Content family (09_CONTENT_ROADMAP.md).

The code references (us, uk, nc) were entered from studio knowledge. build_atlas.py marks each one as verified,
partial or unresolved against the research CSVs; never trust an unverified code in published text.
"""

C = []
def c(**k): C.append(k)

# ============================== NUMBER ==============================
c(id='NUM-NEG-TIMESNEG', dom='NUM', core='Multiplying by a negative number reverses direction on the number line',
  micro='Negative times negative is positive because two half-turns face forward', us=['7.NS.A.2'], uk=['N2'], nc=[],
  pre=[], misc='"Two negatives make a positive" taken as a rule for addition too (−3 + −4 = +7)',
  vis='Arrow on a number line; ×(−1) as a half-turn about 0; two half-turns', proof='Distributivity: 0 = (−a)(b + (−b)) forces (−a)(−b) = ab',
  vd=1, pay='Explain why (−)(−) = + and why it does not apply to addition', title='Why Negative Times Negative Is Positive',
  hook='An arrow flips twice and points forward. "Minus times minus isn\'t a rule. It\'s a turn."', dur=30, s=(4,4,4,4,5,5,5), fam='Maths That Looks Wrong')
c(id='NUM-PRIME-FTA', dom='NUM', core='Every integer > 1 has a unique prime factorisation (Fundamental Theorem of Arithmetic)',
  micro='Prime factors are a number\'s unique fingerprint', us=['6.NS.B.4'], uk=['N4'], nc=['1.2'], pre=[],
  misc='Thinking different factor trees can give different prime factors', vis='Two different factor trees for 360 collapse to the same multiset of primes',
  proof='Existence by strong induction; uniqueness via Euclid\'s lemma', vd=2, pay='Find HCF and LCM from prime fingerprints', title='Every Number Has One Fingerprint',
  hook='Two different factor trees for 360 end in the same primes. "Every whole number has exactly one fingerprint."', dur=35, s=(3,3,4,3,4,4,3), fam='Why This Formula Works')
c(id='NUM-PRIME-HCFLCM', dom='NUM', core='For two positive integers, HCF(a,b) × LCM(a,b) = a × b',
  micro='HCF × LCM = product, seen as overlap of prime sets', us=['6.NS.B.4'], uk=['N4'], nc=['1.2'], pre=['NUM-PRIME-FTA'],
  misc='Extending the product rule to three numbers (false in general)', vis='Venn diagram of prime factors; HCF = overlap, LCM = union; union × overlap = both sets',
  proof='Exponent-wise: min(p,q) + max(p,q) = p + q', vd=2, pay='Check HCF/LCM answers instantly; know it fails for three numbers', title='Why HCF × LCM = The Product',
  hook='Venn circles of primes. "Multiply the overlap by the whole, and you get both numbers multiplied."', dur=35, s=(3,4,3,3,4,4,3), fam='Why This Formula Works')
c(id='NUM-IRR-SQRT2', dom='NUM', core='√2 is irrational', micro='No fraction squares to 2: the halving argument',
  us=['N-RN.B.3','8.NS.A.1'], uk=['N8'], nc=['1.3','A1.7'], pre=['NUM-PRIME-FTA'], misc='Believing a long enough decimal 1.4142… is exactly √2, or that π = 22/7',
  vis='Square of side √2 cannot be tiled by any common unit; parity / infinite-descent animation (Tennenbaum square)', proof='Classic parity proof or Tennenbaum\'s geometric infinite descent',
  vd=3, pay='Understand why some lengths have no fraction; recognise the proof by contradiction pattern', title='Why √2 Can\'t Be a Fraction',
  hook='Two overlapping squares leave a smaller pair, forever. "This square proves √2 isn\'t a fraction."', dur=45, s=(4,4,4,4,3,3,4), fam='Geometry That Explains Itself')
c(id='NUM-IRR-SUMRULES', dom='NUM', core='Rational + irrational is irrational; non-zero rational × irrational is irrational',
  micro='Adding a fraction can\'t cancel infinite non-repetition', us=['N-RN.B.3'], uk=[], nc=['1.3'], pre=['NUM-IRR-SQRT2'],
  misc='Irrational + irrational is always irrational (√2 + (−√2) = 0)', vis='Number line points; closure test', proof='Contradiction: if r + x = q then x = q − r is rational',
  vd=2, pay='Classify sums/products quickly; know the counterexample', title='Can Two Irrationals Add to a Whole Number?',
  hook='√2 + (2 − √2) lands on 2. "Two irrational numbers just made a whole number."', dur=35, s=(4,2,3,3,4,4,3), fam='Maths That Looks Wrong')
c(id='NUM-EXP-ZERONEG', dom='NUM', core='a⁰ = 1 and a⁻ⁿ = 1/aⁿ for a ≠ 0', micro='Zero and negative powers continue the divide-by-a pattern',
  us=['8.EE.A.1'], uk=['N7'], nc=[], pre=[], misc='2⁰ = 0 and 2⁻³ = −8', vis='Staircase of powers of 2 halving step by step through 1 to 1/2, 1/4',
  proof='Index law aᵐ/aⁿ = aᵐ⁻ⁿ with m = n and m = 0', vd=1, pay='Evaluate any integer power without memorising', title='Why Anything to the Power 0 Is 1',
  hook='A tower of 2s halves each step: 8, 4, 2, 1. "The next one isn\'t zero."', dur=30, s=(5,4,4,5,5,5,4), fam='Maths That Looks Wrong')
c(id='NUM-EXP-FRACTIONAL', dom='NUM', core='a^(1/n) is the n-th root; a^(m/n) = (ⁿ√a)ᵐ', micro='Half a power is a square root: (a^½)² = a',
  us=['N-RN.A.1','N-RN.A.2'], uk=['N7'], nc=[], pre=['NUM-EXP-ZERONEG'], misc='a^(1/2) = a/2', vis='Exponential curve 2ˣ: the point at x = ½ has height √2 (the halfway multiplier)',
  proof='Extending (aᵐ)ⁿ = aᵐⁿ to rational exponents', vd=2, pay='Rewrite roots as powers and back', title='What Does a Half Power Mean?',
  hook='"Nine to the power one half is not four and a half." The curve 9ˣ passes through 3 at x = ½.', dur=35, s=(4,4,4,4,4,4,3), fam='Algebra You Can See')
c(id='NUM-SURD-SIMPLIFY', dom='NUM', core='√(ab) = √a·√b for a, b ≥ 0; rationalising denominators', micro='√8 = 2√2: a square hiding inside a square',
  us=['N-RN.A.2'], uk=['N8','N6'], nc=[], pre=['NUM-IRR-SQRT2'], misc='√(a + b) = √a + √b', vis='Square of area 8 split into four squares of area 2 (side √2 each, so side 2√2)',
  proof='(√a·√b)² = ab with both non-negative', vd=2, pay='Simplify surds; avoid the sum misconception', title='Why √8 = 2√2',
  hook='One square of area 8 splits into four of area 2. "The square root of eight is two root two, and you can see it."', dur=35, s=(3,4,4,4,4,4,3), fam='Algebra You Can See')
c(id='NUM-DEC-RECUR', dom='NUM', core='Recurring decimals are fractions; 0.999… = 1', micro='0.999… and 1 are the same number',
  us=['8.NS.A.1'], uk=['N10'], nc=[], pre=[], misc='0.999… is "just below" 1', vis='Zooming number line: every zoom shows no gap; or 1/3 + 1/3 + 1/3',
  proof='Limit of geometric series 9/10 + 9/100 + … = 1; or 10x − x = 9', vd=2, pay='Convert recurring decimals to fractions; understand limits', title='Why 0.999… Equals 1',
  hook='A zoom into the gap between 0.999… and 1 never finds anything. "These are the same number."', dur=40, s=(5,4,4,4,4,4,4), fam='Maths That Looks Wrong')
c(id='NUM-STD-FORM', dom='NUM', core='Standard form a × 10ⁿ, 1 ≤ a < 10', micro='Powers of ten as zoom levels', us=['8.EE.A.3','8.EE.A.4'], uk=['N9'], nc=[], pre=['NUM-EXP-ZERONEG'],
  misc='Treating 32 × 10⁴ as standard form; sign of n for small numbers', vis='Zoom slider through scales (atom to galaxy) with the exponent counting zooms',
  proof='Definition', vd=3, pay='Compare and multiply huge/tiny numbers', title='Standard Form Is Just Zooming', hook='Zoom out ten times, the exponent ticks up.', dur=40, s=(3,3,3,4,5,3,2), fam='Why This Formula Works')
c(id='NUM-BOUNDS', dom='NUM', core='Error intervals and upper/lower bounds of calculations', micro='The maximum of a − b uses the upper a and the lower b',
  us=[], uk=['N15','N16'], nc=[], pre=[], misc='Using upper bounds for every term when subtracting or dividing', vis='Two sliders in their intervals; result range sweeps',
  proof='Monotonicity of + − × ÷ on positive intervals', vd=2, pay='Pick the right bound for each operation', title='The Bounds Trap in Subtraction',
  hook='"To make a − b biggest, you need the smallest b."', dur=35, s=(3,3,4,2,4,4,2), fam='Maths That Looks Wrong')
c(id='NUM-PCT-SUCCESSIVE', dom='NUM', core='Percentage changes multiply: +20% then −20% gives ×0.96', micro='Up 20%, down 20% does not return you to the start',
  us=['7.RP.A.3'], uk=['R9','R16'], nc=[], pre=[], misc='Percentage changes add and cancel', vis='Bar grows 1.2×, then shrinks 0.8× of the new length, landing short',
  proof='1.2 × 0.8 = 0.96', vd=1, pay='Use multipliers for repeated changes; reverse percentages', title='Up 20%, Down 20%: Why You Lose',
  hook='A bar rises 20% then falls 20% and ends short. "Up twenty, down twenty, and you\'ve lost money."', dur=30, s=(5,4,4,5,5,5,3), fam='Maths That Looks Wrong')
c(id='NUM-PCT-REVERSE', dom='NUM', core='Original value = new value ÷ multiplier', micro='Undo a 20% rise by dividing by 1.2, not taking off 20%',
  us=['7.RP.A.3'], uk=['R9'], nc=[], pre=['NUM-PCT-SUCCESSIVE'], misc='Subtracting the same percentage of the new value', vis='Bar model: new value split into 120 parts; 100 of them are the original',
  proof='If new = 1.2·x then x = new/1.2', vd=1, pay='Solve original-value problems', title='The Sale-Price Trap', hook='"£120 after a 20% rise. The original is not £96."', dur=30, s=(4,3,4,4,5,5,3), fam='Maths That Looks Wrong')
c(id='NUM-COMPOUND', dom='NUM', core='Compound growth: A = P(1 + r)ⁿ', micro='Growth on growth: the curve bends up', us=['F-LE.A.1','F-LE.A.2','A-SSE.B.3','F-LE.B.5'], uk=['R16'], nc=[], pre=['NUM-PCT-SUCCESSIVE'],
  misc='Compound interest is simple interest × n', vis='Stacked bars: each year\'s interest computed on the whole previous bar', proof='Induction on n', vd=2,
  pay='Model repeated percentage change', title='Why Compound Interest Bends', hook='Two savings bars, simple vs compound, drift apart.', dur=40, s=(3,3,4,5,5,4,3), fam='Why This Formula Works')
c(id='NUM-COUNT-PRODUCT', dom='NUM', core='Product rule for counting', micro='Outfits multiply, they don\'t add', us=['S-CP.B.9','7.SP.C.8'], uk=['N5'], nc=[], pre=[],
  misc='Adding the number of options', vis='Grid/tree of choices filling a rectangle (3 shirts × 4 trousers = 12 cells)', proof='Bijection with ordered pairs', vd=1,
  pay='Count combinations quickly', title='Why Choices Multiply', hook='3 shirts, 4 trousers: a 3×4 grid lights up 12 outfits.', dur=30, s=(3,4,3,4,5,5,3), fam='Algebra You Can See')
c(id='NUM-COMPLEX-I', dom='NUM', core='i² = −1; multiplying by i rotates 90° in the complex plane', micro='Multiplying by i is a quarter turn',
  us=['N-CN.A.1','N-CN.A.2'], uk=[], nc=[], pre=['NUM-NEG-TIMESNEG'], misc='i is "imaginary" so it has no geometric meaning', vis='Arrow on the plane turning 90° twice to land on −1',
  proof='i·(a + bi) = −b + ai is the rotation (a,b) → (−b,a)', vd=2, pay='See complex multiplication as rotation; i² = −1 as two quarter turns', title='Why i × i = −1',
  hook='An arrow on 1 turns a quarter, then another quarter, and lands on −1.', dur=35, s=(5,5,4,3,4,4,5), fam='One Picture, Several Rules')
c(id='NUM-COMPLEX-QUADROOTS', dom='NUM', core='Quadratics with negative discriminant have complex conjugate roots', micro='When the parabola misses the axis, the roots move off the line',
  us=['N-CN.C.7','A-REI.B.4'], uk=[], nc=[], pre=['NUM-COMPLEX-I','ALG-QUAD-DISCRIM'], misc='"No solution" means no solution in any number system', vis='Parabola lifts off the x-axis; two roots slide off the real line into a mirror pair',
  proof='Quadratic formula with √(negative) = i√|…|', vd=4, pay='Solve x² + 1 = 0 and similar', title='Where Do the Roots Go?', hook='The parabola lifts and its two roots leave the number line.', dur=45, s=(5,4,3,3,3,3,4), fam='One Picture, Several Rules')

# ============================== ALGEBRA ==============================
c(id='ALG-ID-SQUAREBINOM', dom='ALG', core='(a + b)² = a² + 2ab + b²', micro='The square of a sum has two extra rectangles',
  us=['A-SSE.A.2','A-APR.C.4'], uk=['A4'], nc=[], pre=[], misc='(a + b)² = a² + b²', vis='Square of side a + b split into a², b² and two ab rectangles',
  proof='Area decomposition (valid for a, b > 0; the algebra holds for all reals)', vd=1, pay='Never write (a + b)² = a² + b²; expand by picture', title='Why (a + b)² Isn\'t a² + b²',
  hook='A big square minus two small squares leaves two rectangles missing. "The famous mistake, in one picture."', dur=30, s=(5,5,5,5,5,5,5), fam='Algebra You Can See')
c(id='ALG-ID-DIFFSQUARES', dom='ALG', core='a² − b² = (a + b)(a − b)', micro='Cut a corner off a square and slide it into a rectangle',
  us=['A-SSE.A.2'], uk=['A4'], nc=[], pre=['ALG-ID-SQUAREBINOM'], misc='a² − b² = (a − b)²', vis='Square a² with corner b² removed; the L-shape cut and re-glued into an (a + b) × (a − b) rectangle',
  proof='Dissection; algebraic expansion', vd=1, pay='Factorise differences of squares; mental arithmetic 49 × 51 = 50² − 1', title='Why a² − b² = (a + b)(a − b)',
  hook='"49 times 51 in one second: two thousand four hundred ninety nine." An L-shape slides into a rectangle.', dur=35, s=(5,5,5,5,5,5,5), fam='Algebra You Can See')
c(id='ALG-ID-CUBEBINOM', dom='ALG', core='(a + b)³ = a³ + 3a²b + 3ab² + b³', micro='A cube of a sum splits into 8 blocks', us=['A-APR.C.5'], uk=[], nc=[], pre=['ALG-ID-SQUAREBINOM'],
  misc='(a + b)³ = a³ + b³', vis='3D cube of side a + b exploded into blocks', proof='Expansion; binomial theorem', vd=4, pay='Expand cubes; see coefficients 1-3-3-1', title='The Cube That Explains (a + b)³',
  hook='A cube explodes into eight blocks.', dur=40, s=(4,5,3,2,4,2,4), fam='Algebra You Can See')
c(id='ALG-EXP-AREAMODEL', dom='ALG', core='Expanding (x + p)(x + q) = x² + (p + q)x + pq', micro='Multiplying brackets is finding the area of a rectangle',
  us=['A-APR.A.1'], uk=['A4'], nc=[], pre=[], misc='(x + 2)(x + 3) = x² + 6', vis='Rectangle (x + 2) by (x + 3) tiled into four parts', proof='Distributive law', vd=1,
  pay='Expand any double bracket and see why the middle term exists', title='Double Brackets Are Just a Rectangle', hook='"(x + 2)(x + 3) is not x² + 6." Four tiles appear.', dur=30, s=(4,5,5,5,5,5,4), fam='Algebra You Can See')
c(id='ALG-EXP-FACTORQUAD', dom='ALG', core='Factorising x² + bx + c by finding p + q = b, pq = c', micro='Factorising is arranging tiles into a rectangle',
  us=['A-SSE.A.2','A-SSE.B.3'], uk=['A4'], nc=['4.3'], pre=['ALG-EXP-AREAMODEL'], misc='Guessing factors without checking the middle term', vis='Algebra tiles x², 5 x-strips, 6 units snapping into a 2-by-3 corner rectangle',
  proof='Reverse of expansion', vd=2, pay='Factorise trinomials by reasoning, not guessing', title='Factorising Is Building a Rectangle', hook='Loose tiles snap into one rectangle.', dur=35, s=(3,5,5,5,4,4,4), fam='Algebra You Can See')
c(id='ALG-EXP-ALGFRAC', dom='ALG', core='Only common factors cancel in algebraic fractions', micro='(x + 3)/x is not 3',
  us=['A-APR.D.6'], uk=['A4'], nc=[], pre=[], misc='Cancelling terms instead of factors', vis='Test the cancellation with x = 1, 2, 3 on a live readout; then a factor-only cancel',
  proof='a·c/(b·c) = a/b for c ≠ 0', vd=1, pay='Know exactly what may cancel', title='The Cancelling Mistake Everyone Makes', hook='"x plus 3 over x equals 3?" Plug in x = 1: 4.', dur=30, s=(4,2,4,4,5,5,3), fam='Maths That Looks Wrong')
c(id='ALG-EXP-INDEXLAWS', dom='ALG', core='aᵐ·aⁿ = aᵐ⁺ⁿ; (aᵐ)ⁿ = aᵐⁿ', micro='Multiplying powers counts factors', us=['8.EE.A.1'], uk=['A4','N7'], nc=[], pre=[],
  misc='aᵐ·aⁿ = aᵐⁿ; (aᵐ)ⁿ = aᵐ⁺ⁿ', vis='Rows of a\'s concatenated vs arranged in a grid', proof='Counting factors', vd=1, pay='Apply index laws without memorising', title='Why Powers Add When You Multiply',
  hook='Rows of 2s join end to end.', dur=30, s=(3,4,4,5,5,5,3), fam='Algebra You Can See')
c(id='ALG-EQ-BALANCE', dom='ALG', core='Solving linear equations by applying the same operation to both sides', micro='An equation is a balance; keep it level',
  us=['A-REI.A.1','A-REI.B.3','8.EE.C.7'], uk=['A17'], nc=[], pre=[], misc='Moving terms "across" and changing signs without understanding', vis='Balance scale with x-boxes and unit weights', proof='Equality is preserved by applying the same function to both sides',
  vd=2, pay='Solve and explain each step', title='Equations Are a Balance', hook='A balance with 3 boxes and 2 weights on one side.', dur=35, s=(2,4,4,5,5,4,3), fam='Algebra You Can See')
c(id='ALG-INEQ-FLIP', dom='ALG', core='Multiplying or dividing an inequality by a negative number reverses it', micro='Multiplying by −1 is a mirror: the order flips',
  us=['A-REI.B.3'], uk=['A22'], nc=[], pre=['NUM-NEG-TIMESNEG'], misc='Applying the flip when adding/subtracting a negative, or forgetting it', vis='Two points on a number line; ×(−1) reflects them about 0 and their order swaps',
  proof='a < b ⇒ −a > −b (add −a − b to both sides)', vd=1, pay='Know exactly when the sign flips and why', title='Why the Inequality Sign Flips', hook='Two dots swap order in a mirror at zero.', dur=30, s=(5,5,5,5,5,5,4), fam='Maths That Looks Wrong')
c(id='ALG-INEQ-REGIONS', dom='ALG', core='Linear inequalities in two variables define half-planes', micro='y > 2x + 1 is everything above a line', us=['A-REI.D.12'], uk=['A22'], nc=[], pre=['FUN-LIN-SLOPEINT'],
  misc='Shading the wrong side; solid vs dashed lines', vis='Test points light up as true/false and fill a half-plane', proof='Continuity / sign of y − (mx + c)', vd=2,
  pay='Shade regions correctly; read feasible regions', title='A Whole Region of Answers', hook='Thousands of dots turn green on one side of a line.', dur=35, s=(3,4,4,4,5,4,3), fam='Algebra You Can See')
c(id='ALG-SIM-INTERSECT', dom='ALG', core='The solution of two linear equations is the intersection of their lines', micro='Simultaneous equations ask where two lines cross',
  us=['A-REI.C.6','A-REI.D.11','8.EE.C.8'], uk=['A19','A21'], nc=['3.2'], pre=['FUN-LIN-SLOPEINT'], misc='Not seeing the answer as a point (x, y)', vis='Two lines; the crossing point read off; then parallel (none) and coincident (infinitely many)',
  proof='A point satisfies both equations iff it lies on both lines', vd=1, pay='Predict 0/1/∞ solutions from the lines', title='One Answer, None, or Infinitely Many',
  hook='Two lines: cross once, never, or always.', dur=35, s=(4,4,5,5,5,5,4), fam='One Picture, Several Rules')
c(id='ALG-SIM-ELIM', dom='ALG', core='Adding equations preserves the solution set (elimination)', micro='Adding two true balances gives a true balance',
  us=['A-REI.C.5'], uk=['A19'], nc=['3.3','3.3.1','3.3.2'], pre=['ALG-SIM-INTERSECT'], misc='Elimination as a trick with no meaning', vis='Two lines; adding the equations produces a third line through the same crossing point',
  proof='If both equations hold at P, their sum holds at P (A-REI.C.5)', vd=2, pay='Understand why elimination works', title='Why Adding Equations Works',
  hook='Add two equations: a new line swings through the same crossing point.', dur=35, s=(4,5,4,4,4,4,3), fam='One Picture, Several Rules')
c(id='ALG-SIM-CONSIST', dom='ALG', core='Ratios a₁/a₂, b₁/b₂, c₁/c₂ decide unique / no / infinite solutions', micro='Equal slopes, different intercepts: parallel lines never meet',
  us=['A-REI.C.6'], uk=[], nc=['3.2'], pre=['ALG-SIM-INTERSECT'], misc='Memorising the ratio conditions without meaning', vis='Ratio readouts beside the lines as slopes change',
  proof='Slope = −a/b; same slope and intercept ⇔ proportional coefficients', vd=2, pay='Read the solution count from coefficients', title='Read the Answer Count from the Numbers', hook='Coefficients tick; lines turn parallel.', dur=40, s=(2,3,3,2,4,4,3), fam='Why This Formula Works')
c(id='ALG-SIM-NONLINEAR', dom='ALG', core='A line and a circle or parabola meet in 0, 1 or 2 points', micro='A line can cross a circle twice, touch it once, or miss',
  us=['A-REI.C.7'], uk=['A19'], nc=[], pre=['ALG-SIM-INTERSECT','FUN-GRAPH-CIRCLE'], misc='Expecting exactly one solution', vis='Line sweeping across a circle: 2 → 1 (tangent) → 0 intersections, discriminant readout',
  proof='Substitution gives a quadratic; discriminant sign', vd=2, pay='Link tangency to discriminant = 0', title='When a Line Just Touches a Circle', hook='A line slides off a circle: two points, one, none.', dur=40, s=(3,4,4,4,4,4,4), fam='One Picture, Several Rules')
c(id='ALG-QUAD-COMPSQ', dom='ALG', core='x² + bx = (x + b/2)² − (b/2)²', micro='Completing the square literally completes a square',
  us=['A-REI.B.4','A-SSE.B.3'], uk=['A11','A18'], nc=[], pre=['ALG-ID-SQUAREBINOM'], misc='Completing the square as an arbitrary recipe', vis='x² square plus a b·x strip cut in half and moved to two sides; the missing corner (b/2)² added',
  proof='Algebraic identity; the picture for b > 0', vd=2, pay='Complete the square and find the turning point', title='Completing the Square Means It Literally',
  hook='A square and a strip; one missing corner. "This is why it\'s called completing the square."', dur=40, s=(5,5,5,4,4,4,5), fam='Algebra You Can See')
c(id='ALG-QUAD-FORMULA', dom='ALG', core='x = (−b ± √(b² − 4ac)) / 2a', micro='The quadratic formula is completing the square once, in general',
  us=['A-REI.B.4'], uk=['A18'], nc=['4.4'], pre=['ALG-QUAD-COMPSQ'], misc='The formula is something to memorise, not derive', vis='The completed-square picture with letters; the ± as two mirror roots about the axis −b/2a',
  proof='Completing the square on ax² + bx + c = 0', vd=3, pay='Derive the formula; understand ± as symmetry', title='Where the Quadratic Formula Comes From',
  hook='The roots sit symmetrically about one line.', dur=50, s=(4,4,5,4,3,3,4), fam='Why This Formula Works')
c(id='ALG-QUAD-DISCRIM', dom='ALG', core='Discriminant b² − 4ac decides 2, 1 or 0 real roots', micro='The discriminant measures how far the parabola dips below the axis',
  us=['A-REI.B.4'], uk=[], nc=['4.4'], pre=['ALG-QUAD-FORMULA'], misc='A negative discriminant means "no answer"', vis='Parabola rising through the axis; roots merge and vanish as b² − 4ac crosses 0',
  proof='From the formula; vertex height = −Δ/(4a)', vd=2, pay='Predict the number of roots instantly', title='How Many Solutions? Ask One Number', hook='Two roots slide together, merge, vanish.', dur=35, s=(4,5,4,3,4,4,4), fam='One Picture, Several Rules')
c(id='ALG-QUAD-VERTEX', dom='ALG', core='y = a(x − h)² + k has turning point (h, k)', micro='The completed square shows the lowest point',
  us=['F-IF.C.8'], uk=['A11'], nc=[], pre=['ALG-QUAD-COMPSQ'], misc='The vertex x-coordinate is +h for (x + h)²', vis='Parabola sliding as h and k change; vertex dot tracks (h, k)',
  proof='(x − h)² ≥ 0 with equality at x = h', vd=2, pay='Read the turning point from the completed square', title='The Lowest Point Is Hiding in the Square', hook='"(x − 3)² + 2 is lowest at 2, and it happens at x = 3."', dur=35, s=(3,4,4,5,5,4,3), fam='Algebra You Can See')
c(id='ALG-QUAD-ZEROPROD', dom='ALG', core='If ab = 0 then a = 0 or b = 0', micro='Why factorising solves equations', us=['A-SSE.B.3','A-REI.B.4'], uk=['A18'], nc=['4.3'], pre=['ALG-EXP-FACTORQUAD'],
  misc='Applying it to ab = 6 (a = 6 or b = 6)', vis='Rectangle area going to 0 only when a side reaches 0', proof='Field property: no zero divisors', vd=1,
  pay='Solve factorised equations and know when the trick fails', title='Why Factorising Solves Equations', hook='"(x − 2)(x − 5) = 6 does not mean x − 2 = 6."', dur=30, s=(3,3,4,5,5,5,3), fam='Maths That Looks Wrong')
c(id='ALG-POLY-ZEROSGRAPH', dom='ALG', core='Zeros of a polynomial are the x-intercepts of its graph; a degree-n polynomial has at most n real zeros',
  micro='A cubic can cross the axis at most 3 times', us=['A-APR.B.3'], uk=['A12'], nc=['2.2'], pre=[], misc='Every polynomial has as many real zeros as its degree',
  vis='Cubic graph deforming: 3, 2 (touching), 1 crossings', proof='Factor theorem + degree count', vd=2, pay='Read zeros and their count from a graph', title='How Many Times Can a Cubic Cross?',
  hook='A wiggly cubic slides: three crossings, then one.', dur=35, s=(3,4,4,4,4,4,4), fam='One Picture, Several Rules')
c(id='ALG-POLY-SUMPROD', dom='ALG', core='For ax² + bx + c: α + β = −b/a, αβ = c/a', micro='The coefficients are built from the roots',
  us=[], uk=[], nc=['2.3'], pre=['ALG-EXP-AREAMODEL'], misc='Sign errors (α + β = b/a)', vis='Expand a(x − α)(x − β) as an area model; coefficients emerge',
  proof='Expansion and comparing coefficients', vd=2, pay='Write a quadratic from its roots; check roots', title='The Roots Are Hidden in the Coefficients', hook='Two roots, multiply out, read the numbers.', dur=40, s=(3,4,3,1,5,4,3), fam='Why This Formula Works')
c(id='ALG-POLY-REMAINDER', dom='ALG', core='Remainder theorem: p(x) ÷ (x − a) leaves remainder p(a)', micro='The remainder is just the height of the graph at a',
  us=['A-APR.B.2'], uk=[], nc=[], pre=['ALG-POLY-ZEROSGRAPH'], misc='Long division needed to find remainders', vis='Graph of p; the point x = a; the remainder equals the height',
  proof='p(x) = (x − a)q(x) + r; substitute x = a', vd=2, pay='Find remainders and test factors instantly', title='The Remainder Is a Height', hook='Divide a polynomial without dividing.', dur=35, s=(4,4,4,3,5,4,3), fam='One Picture, Several Rules')
c(id='ALG-PROOF-ODDSQUARES', dom='ALG', core='The sum of the first n odd numbers is n²; (n + 1)² − n² = 2n + 1', micro='Odd numbers stack into squares',
  us=[], uk=['A6','A24'], nc=[], pre=[], misc='Checking a few cases counts as proof', vis='L-shaped layers of dots wrapping a square', proof='Induction; L-shape = (n + 1)² − n²',
  vd=1, pay='See a proof without words; tell evidence from proof', title='Add the Odd Numbers, Get a Square', hook='1, 1+3, 1+3+5… each pile becomes a square.', dur=30, s=(5,5,4,3,5,5,4), fam='Geometry That Explains Itself')
c(id='ALG-PROOF-EVENODD', dom='ALG', core='Algebraic proof of parity results (odd + odd = even)', micro='Odd numbers are pairs plus one', us=[], uk=['A6'], nc=['1.2'], pre=[],
  misc='Proof by examples', vis='Dot pairs with a leftover; two leftovers pair up', proof='(2m + 1) + (2n + 1) = 2(m + n + 1)', vd=1, pay='Write a short algebraic proof', title='Why Odd + Odd Is Always Even',
  hook='Two lone dots meet and pair up.', dur=25, s=(3,4,3,3,5,5,3), fam='Algebra You Can See')
c(id='ALG-ITERATION', dom='ALG', core='Iteration xₙ₊₁ = g(xₙ) converging to a root', micro='Cobweb diagrams spiral into the answer', us=[], uk=['A20'], nc=[], pre=['FUN-FUNC-NOTATION'],
  misc='Iteration always converges', vis='Cobweb diagram between y = g(x) and y = x', proof='Fixed point x = g(x) is a root; convergence when |g\'| < 1 (informal)', vd=3,
  pay='Run iterations and know they can diverge', title='Find a Root by Bouncing', hook='A path bounces between a curve and a line into one point.', dur=40, s=(4,5,3,2,3,3,3), fam='Geometry That Explains Itself')
c(id='ALG-SEQ-ARITHNTH', dom='ALG', core='Arithmetic sequence nth term a + (n − 1)d', micro='Constant steps make a straight staircase', us=['F-BF.A.2','F-LE.A.2','F-IF.A.3'], uk=['A23','A25'], nc=['5.2','5.3'], pre=[],
  misc='nth term = dn (forgetting the shift) or using n instead of n − 1', vis='Staircase of bars with equal rises; the line through the tops', proof='Induction', vd=1, pay='Write the nth term and link to linear graphs',
  title='Why the nth Term Has n − 1', hook='Bars climb in equal steps; the first step is free.', dur=30, s=(2,4,4,4,5,5,3), fam='Why This Formula Works')
c(id='ALG-SEQ-ARITHSUM', dom='ALG', core='Sum of an AP: S = n(a + l)/2', micro='Two copies of the staircase make a rectangle (Gauss)', us=[], uk=[], nc=['5.4'], pre=['ALG-SEQ-ARITHNTH'],
  misc='Multiplying the average of first and last terms by the wrong count', vis='Staircase + rotated copy = rectangle n × (a + l)', proof='Pairing / dissection', vd=1,
  pay='Sum any arithmetic series instantly', title='1 + 2 + … + 100 in One Picture', hook='"1 plus 2 plus up to 100: five thousand fifty." Two staircases click into a rectangle.', dur=35, s=(5,5,4,2,5,5,4), fam='Geometry That Explains Itself')
c(id='ALG-SEQ-QUADNTH', dom='ALG', core='Quadratic sequences have constant second differences; nth term an² + bn + c with 2a = second difference',
  micro='Second differences reveal the n² part', us=[], uk=['A24','A25'], nc=[], pre=['ALG-SEQ-ARITHNTH'], misc='a equals the second difference (it is half)',
  vis='Growing square patterns; first and second difference rows; a square peeled off', proof='Δ²(an²) = 2a', vd=2, pay='Find the quadratic nth term', title='Why the Second Difference Is Halved',
  hook='"The second difference is 6, so a is 3, not 6."', dur=40, s=(3,3,4,2,4,4,3), fam='Why This Formula Works')
c(id='ALG-SEQ-GEOM', dom='ALG', core='Geometric sequences; finite sum a(1 − rⁿ)/(1 − r)', micro='A geometric sum: shift and subtract', us=['A-SSE.B.4','F-LE.A.2'], uk=['A24'], nc=[], pre=['NUM-COMPOUND'],
  misc='Treating geometric growth as linear', vis='Stack S and r·S; all but two terms cancel', proof='S − rS = a − arⁿ', vd=2, pay='Sum geometric series (mortgages, doubling)', title='The Shift-and-Subtract Trick',
  hook='Two rows of terms slide and almost everything cancels.', dur=40, s=(3,4,4,3,4,4,4), fam='Why This Formula Works')
c(id='ALG-SEQ-GEOMINF', dom='ALG', core='½ + ¼ + ⅛ + … = 1', micro='Infinitely many pieces fill exactly one square', us=['A-SSE.B.4'], uk=[], nc=[], pre=['ALG-SEQ-GEOM'],
  misc='An infinite sum must be infinite', vis='Unit square halved repeatedly; pieces fill it', proof='Partial sums 1 − 2⁻ⁿ → 1', vd=1, pay='Understand convergent sums; links to 0.999…',
  title='Infinitely Many Pieces, One Square', hook='A square fills with halves forever, but never overflows.', dur=30, s=(5,5,3,2,4,5,4), fam='Maths That Looks Wrong')

# ============================== FUNCTIONS, GRAPHS, COORDINATES ==============================
c(id='FUN-LIN-SLOPESIM', dom='FUN', core='The slope of a line is the same between any two points (similar triangles)', micro='Every slope triangle on a line is similar',
  us=['8.EE.B.6','F-IF.B.6'], uk=['A10','R14'], nc=[], pre=['GEO-SIM-SCALE'], misc='Gradient depends on which points you pick', vis='Slope triangles of different sizes sliding along a line, all the same shape',
  proof='AA similarity of slope triangles (8.EE.B.6)', vd=1, pay='Compute gradient from any two points with confidence', title='Why a Straight Line Has One Slope',
  hook='Triangles of every size slide along a line and stay the same shape.', dur=30, s=(3,5,5,5,5,5,4), fam='One Picture, Several Rules')
c(id='FUN-LIN-SLOPEINT', dom='FUN', core='y = mx + c: m is the gradient, c the y-intercept', micro='m tilts, c slides', us=['8.F.A.3','F-LE.A.2','8.F.B.4','S-ID.C.7'], uk=['A9','A10'], nc=[], pre=['FUN-LIN-SLOPESIM'],
  misc='Confusing m and c; gradient as "steepness" only, ignoring sign', vis='Two sliders: m rotates the line about (0, c); c translates it', proof='Definition', vd=1, pay='Sketch any line from its equation',
  title='Two Numbers Draw Every Line', hook='Two dials draw every straight line.', dur=30, s=(2,4,4,5,5,5,3), fam='Algebra You Can See')
c(id='FUN-LIN-PERP', dom='FUN', core='Perpendicular gradients multiply to −1', micro='Turning a line 90° turns slope m into −1/m',
  us=['G-GPE.B.5','G-GPE.B.4'], uk=['A9'], nc=[], pre=['FUN-LIN-SLOPESIM'], misc='Perpendicular slope is −m or 1/m', vis='A slope triangle (run 3, rise 2) rotated 90°: run and rise swap and one sign flips',
  proof='Rotation (a, b) → (−b, a) maps slope b/a to −a/b', vd=1, pay='Find perpendicular lines and prove right angles on grids', title='Why Perpendicular Slopes Multiply to −1',
  hook='A slope triangle turns 90° and its numbers swap.', dur=35, s=(4,5,5,5,5,5,4), fam='One Picture, Several Rules')
c(id='FUN-COORD-DISTANCE', dom='FUN', core='Distance between (x₁, y₁) and (x₂, y₂) = √((Δx)² + (Δy)²)', micro='The distance formula is Pythagoras on the grid',
  us=['G-GPE.B.7','8.G.B.8'], uk=['G20','G11'], nc=['7.2'], pre=['GEO-PYTH-REARRANGE'], misc='Adding coordinates or forgetting to square', vis='Two points; the right triangle drops out; squares on its sides',
  proof='Pythagoras', vd=1, pay='Find any distance on a grid', title='The Distance Formula Is Pythagoras', hook='A segment on a grid grows its right triangle.', dur=30, s=(3,5,5,5,5,5,4), fam='One Picture, Several Rules')
c(id='FUN-COORD-SECTION', dom='FUN', core='Point dividing AB in ratio m : n', micro='Walk m/(m + n) of the way along each axis', us=['G-GPE.B.6'], uk=['A8','R7'], nc=['7.3'], pre=['FUN-COORD-DISTANCE'],
  misc='Swapping m and n', vis='A walker on segment AB; its shadows on both axes move proportionally', proof='Similar triangles on the axes', vd=2, pay='Find midpoints and ratio points', title='Splitting a Segment in a Ratio',
  hook='Walk two-thirds of the way; your shadows do too.', dur=35, s=(2,4,4,4,5,4,3), fam='Why This Formula Works')
c(id='FUN-GRAPH-CIRCLE', dom='FUN', core='x² + y² = r² is the circle of radius r about the origin', micro='Every point at distance r: Pythagoras traces a circle',
  us=['G-GPE.A.1'], uk=['A16'], nc=[], pre=['FUN-COORD-DISTANCE'], misc='x² + y² = r is a circle of radius r', vis='A point keeps distance r; its right triangle\'s legs are x and y', proof='Distance formula',
  vd=1, pay='Recognise and write circle equations', title='Why x² + y² = r² Is a Circle', hook='A right triangle spins and its corner draws a circle.', dur=30, s=(3,5,5,4,5,5,4), fam='One Picture, Several Rules')
c(id='FUN-GRAPH-CIRCLETAN', dom='FUN', core='The tangent to a circle at P is perpendicular to OP', micro='Tangent gradient = −1 / (radius gradient)', us=['G-C.A.2'], uk=['A16','G10'], nc=['10.2'], pre=['FUN-LIN-PERP','GEO-CIR-TANRADIUS'],
  misc='Using the radius gradient for the tangent', vis='Radius to (3, 4) slope 4/3; tangent slope −3/4', proof='Tangent ⟂ radius', vd=2, pay='Find the tangent line at a point', title='The Tangent at (3, 4)',
  hook='One radius, one right angle, one tangent equation.', dur=35, s=(3,4,4,3,5,4,4), fam='One Picture, Several Rules')
c(id='FUN-GRAPH-TRANSLATE', dom='FUN', core='y = f(x + a) shifts the graph left by a; f(x) + a shifts up', micro='Plus inside moves left',
  us=['F-BF.B.3'], uk=['A13'], nc=[], pre=['FUN-FUNC-NOTATION'], misc='f(x + 2) moves right', vis='Point on f at x; f(x + 2) needs x two smaller to reach the same height; whole graph slides left',
  proof='(x, y) on f ⇔ (x − a, y) on f(x + a)', vd=2, pay='Translate graphs correctly', title='Why f(x + 2) Moves Left', hook='"Plus two moves the graph left." A parabola slides the wrong way.', dur=35, s=(5,5,5,4,4,4,4), fam='Maths That Looks Wrong')
c(id='FUN-GRAPH-REFLECT', dom='FUN', core='−f(x) reflects in the x-axis; f(−x) in the y-axis', micro='Minus outside flips up-down, minus inside flips left-right',
  us=['F-BF.B.3'], uk=['A13'], nc=[], pre=['FUN-GRAPH-TRANSLATE'], misc='Mixing the two reflections', vis='A curve and its two reflections', proof='Coordinates (x, −y) and (−x, y)', vd=1, pay='Reflect graphs correctly',
  title='Two Minus Signs, Two Mirrors', hook='One minus sign flips the graph sideways.', dur=30, s=(3,4,4,4,5,5,3), fam='Algebra You Can See')
c(id='FUN-GRAPH-EXPVSLIN', dom='FUN', core='Exponential growth eventually exceeds any linear or polynomial growth', micro='Doubling overtakes adding, always',
  us=['F-LE.A.1','F-LE.A.3'], uk=['A12','R16'], nc=[], pre=['NUM-COMPOUND'], misc='Large linear head-starts win forever', vis='Race: 1000 + 100x vs 2ˣ; the curve overtakes',
  proof='Ratio 2ˣ/(polynomial) → ∞', vd=1, pay='Compare growth models', title='Doubling Always Wins', hook='A huge head start, and doubling still overtakes it.', dur=30, s=(4,4,4,4,4,5,3), fam='Maths That Looks Wrong')
c(id='FUN-GRAPH-RECIP', dom='FUN', core='y = 1/x has asymptotes x = 0 and y = 0', micro='1/x never touches the axes', us=['F-IF.C.7'], uk=['A12'], nc=[], pre=[],
  misc='1/0 = 0 or ∞', vis='Rectangles of area 1 under the hyperbola; as x → 0 the height shoots up', proof='xy = 1', vd=2, pay='Sketch reciprocal graphs; inverse proportion', title='Why 1/x Never Touches Zero',
  hook='Every rectangle under this curve has area 1.', dur=35, s=(4,5,3,4,4,4,4), fam='One Picture, Several Rules')
c(id='FUN-GRAPH-AREAUNDER', dom='FUN', core='Area under a velocity–time graph is distance; gradient of distance–time is speed', micro='Area under speed = distance',
  us=['F-IF.B.6','N-Q.A.1'], uk=['A14','A15','R14','R15'], nc=[], pre=['FUN-LIN-SLOPESIM'], misc='Reading the height of a v–t graph as distance', vis='Tank filling at 2 L/min for 3 min; the rectangle under the rate graph = 6 L (channel hit)',
  proof='Constant rate × time; trapezium sums for piecewise-linear', vd=2, pay='Read kinematics graphs both ways', title='Why the Area Under Speed Is Distance',
  hook='A tank fills; a rectangle under a graph fills by the same amount.', dur=40, s=(4,5,5,4,4,4,5), fam='One Picture, Several Rules')
c(id='FUN-FUNC-NOTATION', dom='FUN', core='Function notation; domain and range', micro='A function is a machine: one input, one output', us=['F-IF.A.1','F-IF.A.2','8.F.A.1'], uk=['A7'], nc=[], pre=[],
  misc='f(x) means f × x', vis='Input/output machine feeding a graph', proof='Definition', vd=2, pay='Read and evaluate f(3)', title='f(x) Is Not f Times x', hook='"f of 3 is not f times 3."', dur=30, s=(2,3,4,4,5,4,3), fam='Algebra You Can See')
c(id='FUN-FUNC-COMPINV', dom='FUN', core='Inverse functions undo; their graphs reflect in y = x', micro='An inverse is the mirror image in y = x', us=['F-BF.B.4'], uk=['A7'], nc=[], pre=['FUN-FUNC-NOTATION'],
  misc='f⁻¹(x) = 1/f(x)', vis='Graph of f and its reflection in y = x; input/output swapped', proof='(a, b) on f ⇔ (b, a) on f⁻¹', vd=2, pay='Find and sketch inverses', title='The Inverse Is a Mirror',
  hook='"f inverse is not one over f." The graph folds over y = x.', dur=35, s=(4,4,4,4,4,4,3), fam='Maths That Looks Wrong')
c(id='FUN-TRIG-GRAPHS', dom='FUN', core='Sine and cosine graphs come from the unit circle', micro='The sine wave is the height of a point going round a circle',
  us=['F-TF.A.2','F-IF.C.7'], uk=['A12'], nc=[], pre=['TRG-RATIO-SIMILAR'], misc='Trig functions only exist for 0–90°', vis='Unit circle feeding a wave (built: sin_to_cos_short)', proof='Definition via unit circle', vd=2,
  pay='Sketch sin/cos/tan for any angle', title='Where the Sine Wave Comes From', hook='A point circles; its height draws a wave.', dur=35, s=(4,5,4,4,5,4,5), fam='One Picture, Several Rules')
c(id='FUN-TRIG-RADIAN', dom='FUN', core='One radian is the angle whose arc equals the radius', micro='Half a turn is π radii of arc', us=['F-TF.A.1','G-C.B.5'], uk=[], nc=[], pre=['GEO-CIR-ARCSECTOR'],
  misc='Radians are degrees in disguise / π = 180', vis='Radius bent onto the rim; about 3.14 fit in half a turn', proof='Arc = rθ', vd=2, pay='Convert and use radians', title='What a Radian Actually Is',
  hook='A radius peels off and wraps the rim, three and a bit times per half turn.', dur=30, s=(4,5,4,3,5,4,4), fam='Why This Formula Works')

# ============================== RATIO, PROPORTION, SIMILARITY ==============================
c(id='RAT-SHARE-BAR', dom='RAT', core='Sharing in a ratio with a bar model', micro='Ratios count equal parts', us=['6.RP.A.3'], uk=['R5','R4'], nc=[], pre=[],
  misc='Dividing by the ratio numbers directly', vis='Bar split into 3 + 5 equal blocks', proof='Proportional reasoning', vd=1, pay='Share any amount in a ratio', title='Ratio Sharing in One Bar', hook='£40 in the ratio 3 : 5 — eight equal blocks.', dur=25, s=(2,4,4,4,5,5,2), fam='Algebra You Can See')
c(id='RAT-PROP-INVERSE', dom='RAT', core='y ∝ 1/x: doubling x halves y; xy constant', micro='Inverse proportion keeps the rectangle\'s area fixed',
  us=['A-CED.A.2'], uk=['R10','R13'], nc=[], pre=['FUN-GRAPH-RECIP'], misc='Inverse means y decreases linearly', vis='Rectangle of fixed area stretching while its corner traces y = k/x', proof='xy = k', vd=1,
  pay='Recognise and model inverse proportion', title='Inverse Proportion Is a Rectangle', hook='A rectangle stretches; its area never changes; its corner draws a curve.', dur=30, s=(3,5,4,4,5,5,4), fam='One Picture, Several Rules')
c(id='RAT-SCALE-AREAVOL', dom='RAT', core='Scaling lengths by k scales areas by k² and volumes by k³', micro='Double the size: 4× the paint, 8× the material',
  us=['7.G.A.1','G-MG.A.1'], uk=['G19','R12'], nc=[], pre=['GEO-SIM-SCALE'], misc='Doubling lengths doubles area/volume', vis='Unit square → 2× has 4 copies; unit cube → 8 copies',
  proof='Counting copies; area/volume scale under similarity', vd=1, pay='Scale areas and volumes of similar shapes', title='Twice as Big Is 8 Times as Heavy',
  hook='A cube doubles in size and splits into 8 originals.', dur=30, s=(5,5,5,5,5,5,4), fam='Maths That Looks Wrong')
c(id='RAT-SPEED-COMPOUND', dom='RAT', core='Compound measures: speed = distance/time; average speed of a round trip is not the mean of speeds',
  micro='Average speed is total distance over total time', us=['N-Q.A.1','7.RP.A.2','G-MG.A.2'], uk=['R11','N13'], nc=[], pre=[], misc='Average of 30 and 60 km/h is 45 km/h',
  vis='Two legs of equal distance: time bars show the slow leg takes twice as long', proof='Harmonic mean 2ab/(a + b)', vd=1, pay='Compute average speed correctly',
  title='The Average Speed Trap', hook='"Drive there at 30, back at 60. Average 45? No: 40."', dur=30, s=(5,4,4,4,5,5,3), fam='Maths That Looks Wrong')

# ============================== GEOMETRY ==============================
c(id='GEO-ANG-TRISUM', dom='GEO', core='Interior angles of a triangle sum to 180°', micro='Three angles tear off and line up on a straight line',
  us=['G-CO.C.10','8.G.A.5'], uk=['G3'], nc=[], pre=['GEO-ANG-PARALLEL'], misc='Bigger triangles have bigger angle sums', vis='Parallel line through the apex; alternate angles slide into a straight line',
  proof='Alternate angles with a parallel through one vertex', vd=1, pay='Prove, not just recall, the 180° rule', title='Why Every Triangle Adds to 180°', hook='Three corners tear off and make a straight line.', dur=30, s=(3,5,4,5,5,5,5), fam='Geometry That Explains Itself')
c(id='GEO-ANG-SPHERE270', dom='GEO', core='On a sphere, triangle angle sums exceed 180° (Euclidean parallel postulate fails)', micro='A triangle with three right angles exists on a globe',
  us=[], uk=[], nc=[], pre=['GEO-ANG-TRISUM'], misc='180° is true on every surface', vis='Globe triangle: pole + two equator points 90° apart', proof='Girard: excess = area / R²', vd=4,
  pay='Know the hidden flat-plane assumption', title='This Triangle Has Three Right Angles', hook='Built (triangle_270_short): 62–64.5% stayed to watch.', dur=50, s=(5,5,3,2,4,2,4), fam='Maths That Looks Wrong')
c(id='GEO-ANG-PARALLEL', dom='GEO', core='Alternate and corresponding angles on parallel lines are equal', micro='Slide a crossing along parallel lines: the angles travel with it',
  us=['8.G.A.5','G-CO.C.9'], uk=['G3'], nc=[], pre=[], misc='Confusing alternate with co-interior', vis='Transversal pattern translated along the parallels', proof='Translation preserves angles (or parallel postulate)', vd=1,
  pay='Name and use angle pairs', title='Parallel Lines Copy Angles', hook='An X slides along two rails and its angles copy.', dur=25, s=(2,4,4,5,5,5,3), fam='Geometry That Explains Itself')
c(id='GEO-ANG-POLYSUM', dom='GEO', core='Interior angle sum (n − 2) × 180°; exterior angles sum to 360°', micro='Walk around any polygon: you turn exactly once',
  us=['G-CO.C.10'], uk=['G3'], nc=[], pre=['GEO-ANG-TRISUM'], misc='Exterior sum depends on the number of sides', vis='A walker turning at each corner; the turns add to one full turn; shrink the polygon to a point',
  proof='Total turning of a simple closed convex polygon = 360°; triangulation for interior', vd=2, pay='Find any polygon angle without formulas', title='Every Polygon Turns You Exactly Once',
  hook='Walk round a polygon and you face the start again: one full turn.', dur=35, s=(4,5,4,5,5,4,4), fam='Geometry That Explains Itself')
c(id='GEO-TRF-RIGID', dom='GEO', core='Rotations, reflections and translations preserve length and angle', micro='Rigid motions move shapes without changing them',
  us=['G-CO.A.2','G-CO.A.4','G-CO.A.5','G-CO.B.6','8.G.A.1','8.G.A.2','8.G.A.3'], uk=['G7','G24'], nc=[], pre=[], misc='Rotation changes size; reflection line confusion', vis='Shape moved by each motion with live length/angle readouts', proof='Definitions as isometries', vd=2,
  pay='Describe transformations precisely', title='Three Moves That Change Nothing', hook='A shape spins, flips, slides: every measurement stays.', dur=35, s=(2,4,3,5,5,4,3), fam='Geometry That Explains Itself')
c(id='GEO-TRF-TWOREFLECT', dom='GEO', core='Two reflections in intersecting lines compose to a rotation by twice the angle between them', micro='Two mirrors make a turn',
  us=['G-CO.A.5'], uk=['G8'], nc=[], pre=['GEO-TRF-RIGID'], misc='Two reflections cancel out', vis='Shape reflected in two mirrors at 30°; the result is a 60° rotation', proof='Composition of reflections', vd=2, pay='Compose transformations',
  title='Two Mirrors Make a Rotation', hook='Two mirrors at 30° turn a shape by 60°.', dur=35, s=(5,5,3,3,4,4,4), fam='Geometry That Explains Itself')
c(id='GEO-TRF-ENLARGENEG', dom='GEO', core='Enlargement with a negative scale factor goes through the centre and inverts', micro='Scale factor −1 is a half-turn',
  us=[], uk=['G7'], nc=[], pre=['GEO-SIM-SCALE'], misc='Negative scale factor makes the shape smaller', vis='Rays from the centre; image lands on the opposite side, rotated 180°', proof='Vector OP\' = k·OP', vd=2,
  pay='Draw negative enlargements', title='What a Negative Scale Factor Does', hook='A shape passes through a point and comes out upside down.', dur=30, s=(4,5,3,3,5,4,3), fam='Maths That Looks Wrong')
c(id='GEO-CONG-CRITERIA', dom='GEO', core='SSS, SAS, ASA, RHS guarantee congruence; SSA does not', micro='Two sides and a non-included angle can make two triangles',
  us=['G-CO.B.7','G-CO.B.8'], uk=['G5'], nc=[], pre=[], misc='SSA (or AAA) proves congruence', vis='Swinging side of fixed length hits the base line twice: two different triangles', proof='Construction; ambiguous case', vd=2,
  pay='Choose a valid congruence condition', title='The Missing Congruence Rule', hook='Same two sides, same angle, two different triangles.', dur=35, s=(5,5,4,5,4,4,4), fam='Maths That Looks Wrong')
c(id='GEO-CONG-ISOSCELES', dom='GEO', core='Base angles of an isosceles triangle are equal', micro='Fold it and the angles land on each other',
  us=['G-CO.C.10'], uk=['G6'], nc=[], pre=['GEO-TRF-RIGID'], misc='Equal sides imply all angles equal', vis='Isosceles triangle folded on its axis of symmetry', proof='Reflection in the bisector of the apex angle (SAS)', vd=1,
  pay='Use isosceles facts in angle chases', title='Fold It: The Isosceles Rule', hook='A triangle folds and two angles meet exactly.', dur=25, s=(2,4,3,5,5,5,4), fam='Geometry That Explains Itself')
c(id='GEO-SIM-SCALE', dom='GEO', core='Similar figures: equal angles, proportional sides (scale factor)', micro='Similar means one is a zoom of the other',
  us=['G-SRT.A.1','G-SRT.A.2','8.G.A.4'], uk=['G6','G7','R2'], nc=['6.2'], pre=[], misc='Similar = looks alike; adding instead of multiplying lengths', vis='Dilation from a centre; ratios readout constant', proof='Dilation properties', vd=1,
  pay='Find missing sides of similar shapes', title='Similar Means Zoomed', hook='A triangle zooms from a point; every ratio stays.', dur=30, s=(2,4,4,5,5,5,4), fam='Geometry That Explains Itself')
c(id='GEO-SIM-AA', dom='GEO', core='Two equal angles are enough for similar triangles', micro='Fix two angles and only the size can change',
  us=['G-SRT.A.3','G-SRT.B.5'], uk=['G6'], nc=['6.4'], pre=['GEO-SIM-SCALE','GEO-ANG-TRISUM'], misc='Needing all three sides', vis='Two fixed angles; the third side slides parallel, scaling the triangle', proof='Third angle forced; dilation', vd=1,
  pay='Spot similar triangles fast', title='Two Angles Are Enough', hook='Lock two angles: the triangle can only grow or shrink.', dur=30, s=(3,5,4,5,5,5,4), fam='Geometry That Explains Itself')
c(id='GEO-SIM-BPT', dom='GEO', core='A line parallel to one side of a triangle divides the other two sides proportionally (BPT)', micro='Slide a parallel cut: the ratios stay equal',
  us=['G-SRT.B.4'], uk=['G6','R12'], nc=['6.3'], pre=['GEO-SIM-AA'], misc='The cut divides sides equally, not proportionally', vis='Parallel line sliding with live ratio readouts (built: bpt_other_thales_short)',
  proof='Equal-area triangles (NCERT Th. 6.1) or similarity', vd=2, pay='Solve cut-triangle problems', title='Cut Parallel, Ratios Match', hook='Built.', dur=40, s=(3,4,4,4,4,4,3), fam='Geometry That Explains Itself')
c(id='GEO-PYTH-REARRANGE', dom='GEO', core='Pythagoras: a² + b² = c² for right triangles', micro='Four triangles rearranged inside one square',
  us=['8.G.B.6','8.G.B.7'], uk=['G6','G20'], nc=[], pre=[], misc='Applies to any triangle; c is any side', vis='Square of side a + b with four copies of the triangle; rearranging leaves c² or a² + b² empty',
  proof='Dissection proof', vd=1, pay='Prove and apply Pythagoras', title='The 4-Triangle Proof of Pythagoras', hook='Four triangles slide; the empty space changes shape but not size.', dur=35, s=(4,5,5,5,5,5,5), fam='Geometry That Explains Itself')
c(id='GEO-PYTH-SIMILAR', dom='GEO', core='Proof of Pythagoras by the altitude and similar triangles', micro='The altitude cuts a right triangle into two smaller copies of itself',
  us=['G-SRT.B.4'], uk=['G6'], nc=[], pre=['GEO-SIM-AA','GEO-PYTH-REARRANGE'], misc='Similarity and Pythagoras are unrelated', vis='Right triangle split by altitude into two similar copies; areas scale with hypotenuse²',
  proof='Areas of similar figures ∝ square of hypotenuse; small + small = big', vd=3, pay='See Pythagoras as a similarity fact', title='A Right Triangle Contains Two Copies of Itself',
  hook='One cut, and a triangle becomes two smaller copies of itself.', dur=40, s=(5,5,4,4,4,3,5), fam='One Picture, Several Rules')
c(id='GEO-PYTH-CONVERSE', dom='GEO', core='If a² + b² = c² then the triangle is right-angled', micro='3-4-5 rope makes a perfect right angle',
  us=['8.G.B.6'], uk=['G20'], nc=['A1.6'], pre=['GEO-PYTH-REARRANGE'], misc='Converse assumed without justification; any near-fit counts', vis='Rope with 12 knots forming 3-4-5; hinge angle locks at 90°', proof='SSS with a right triangle of the same legs', vd=2,
  pay='Test for right angles', title='Make a Right Angle with a Rope', hook='A knotted rope snaps into a right angle.', dur=30, s=(4,4,4,4,5,4,3), fam='Geometry That Explains Itself')
c(id='GEO-PYTH-3D', dom='GEO', core='Space diagonal of a cuboid √(a² + b² + c²)', micro='Pythagoras twice', us=['8.G.B.7'], uk=['G20'], nc=[], pre=['GEO-PYTH-REARRANGE'],
  misc='Adding edge lengths', vis='Box with floor diagonal then rising diagonal', proof='Two right triangles', vd=3, pay='Find 3D lengths', title='Longest Pencil in a Box', hook='Will a 30 cm pencil fit in this box?', dur=35, s=(4,4,4,4,5,3,3), fam='Why This Formula Works')
c(id='GEO-TRI-MIDPOINT', dom='GEO', core='The segment joining two side midpoints is parallel to the third side and half as long', micro='Midpoints cut a half-size copy',
  us=['G-CO.C.10'], uk=['G6'], nc=[], pre=['GEO-SIM-SCALE'], misc='Only true for special triangles', vis='Drag a vertex; the midsegment stays parallel and exactly half', proof='SAS similarity (scale ½)', vd=1, pay='Use the midpoint theorem; leads to Varignon',
  title='Join the Midpoints', hook='Drag the triangle: this line stays exactly half.', dur=30, s=(3,5,4,4,5,5,5), fam='Geometry That Explains Itself')
c(id='GEO-TRI-MEDIANS', dom='GEO', core='The three medians are concurrent at the centroid, which divides each 2 : 1', micro='Every triangle balances on one point',
  us=['G-CO.C.10'], uk=[], nc=[], pre=['GEO-TRI-MIDPOINT'], misc='The centroid is the midpoint of a median', vis='Cardboard triangle balancing on a pin; medians meet; 2 : 1 marks', proof='Midpoint theorem / vectors', vd=2,
  pay='Locate the centroid; know the 2:1 ratio', title='The Point Where Any Triangle Balances', hook='Any triangle balances on exactly one point.', dur=35, s=(4,4,3,3,4,4,4), fam='Geometry That Explains Itself')
c(id='GEO-QUAD-VARIGNON', dom='GEO', core='Midpoints of any quadrilateral form a parallelogram', micro='Messy shape, perfect parallelogram',
  us=['G-CO.C.11'], uk=['G6'], nc=[], pre=['GEO-TRI-MIDPOINT'], misc='Only true for nice quadrilaterals', vis='Built: varignon_parallelogram_short', proof='Two applications of the midpoint theorem', vd=2,
  pay='Use the midpoint theorem twice', title='Messy Shape, Perfect Parallelogram', hook='Built.', dur=45, s=(4,5,3,3,5,4,4), fam='Geometry That Explains Itself')
c(id='GEO-QUAD-PARAPROPS', dom='GEO', core='Parallelogram properties: opposite sides equal, diagonals bisect each other', micro='A half-turn maps a parallelogram onto itself',
  us=['G-CO.C.11'], uk=['G4'], nc=[], pre=['GEO-TRF-RIGID'], misc='Diagonals are equal / perpendicular in every parallelogram', vis='Half-turn about the diagonal crossing', proof='ASA congruence / rotational symmetry', vd=2,
  pay='Derive properties instead of memorising lists', title='One Spin Proves Four Facts', hook='Spin a parallelogram half a turn: it lands on itself.', dur=35, s=(3,5,3,4,5,4,3), fam='One Picture, Several Rules')
c(id='GEO-CIR-THALES', dom='GEO', core='An angle inscribed in a semicircle is a right angle (P on the circle, P ≠ A, B)', micro='Any point on the circle sees the diameter at 90°',
  us=['G-C.A.2'], uk=['G10'], nc=[], pre=['GEO-CONG-ISOSCELES','GEO-ANG-TRISUM'], misc='Any triangle in a semicircle; the converse confused with the theorem', vis='Built (thales_always_90_short): two isosceles triangles 2α + 2β = 180°',
  proof='Isosceles triangles + angle sum (05 worked example)', vd=1, pay='Spot right angles in circle problems', title='Always 90°', hook='Built: 120K views, 9.3 subs per 1K engaged.', dur=45, s=(4,5,5,5,5,5,5), fam='Geometry That Explains Itself')
c(id='GEO-CIR-INSCRIBED', dom='GEO', core='The inscribed angle is half the central angle; angles in the same segment are equal', micro='Every point on an arc sees a chord at the same angle',
  us=['G-C.A.2'], uk=['G10'], nc=[], pre=['GEO-CIR-THALES'], misc='Angle depends on where the point is on the arc', vis='Built (inscribed_angle_short)', proof='Isosceles triangles via the centre (three cases)', vd=2,
  pay='Use same-segment and centre-angle facts', title='Same Arc, Same Angle', hook='Built.', dur=50, s=(3,5,4,4,4,4,5), fam='Geometry That Explains Itself')
c(id='GEO-CIR-CYCLIC', dom='GEO', core='Opposite angles of a cyclic quadrilateral sum to 180°', micro='Two inscribed angles on one circle share the whole turn',
  us=['G-C.A.3'], uk=['G10'], nc=[], pre=['GEO-CIR-INSCRIBED'], misc='Opposite angles are equal', vis='Quadrilateral vertex sliding on the circle with live sum 180°; central angles 2x + 2y = 360°', proof='Inscribed angle theorem', vd=2,
  pay='Use cyclic quadrilateral facts', title='These Angles Always Add to 180', hook='Drag a corner around the circle; the pair still adds to 180.', dur=40, s=(3,5,4,4,5,4,4), fam='Geometry That Explains Itself')
c(id='GEO-CIR-TANRADIUS', dom='GEO', core='A tangent is perpendicular to the radius at the point of contact', micro='The shortest path from the centre to the tangent line is the radius',
  us=['G-C.A.2'], uk=['G10','G2'], nc=['10.2'], pre=[], misc='Tangent meets the radius at any angle', vis='Points sliding along the tangent; distance to centre readout minimal at the contact point', proof='Every other point on the tangent lies outside the circle, so OP is the shortest distance', vd=1,
  pay='Use tangent ⟂ radius in problems', title='Why a Tangent Meets the Radius at 90°', hook='Slide along a tangent: the closest point to the centre is the touch point.', dur=30, s=(3,5,4,5,5,5,4), fam='Geometry That Explains Itself')
c(id='GEO-CIR-TANEQUAL', dom='GEO', core='Two tangents from an external point are equal in length', micro='Fold along the line to the centre: the tangents swap',
  us=['G-C.A.4'], uk=['G10'], nc=['10.3'], pre=['GEO-CIR-TANRADIUS'], misc='Equal only for special positions', vis='Kite OAPB folded on OP', proof='RHS congruence', vd=1, pay='Use equal tangents (incircle problems)', title='Two Tangents, Always Equal',
  hook='Move the point anywhere: the two tangent lengths stay equal.', dur=30, s=(3,5,4,4,5,5,4), fam='Geometry That Explains Itself')
c(id='GEO-CIR-ALTSEG', dom='GEO', core='Alternate segment theorem: tangent–chord angle equals the inscribed angle in the opposite segment', micro='The tangent "sees" the chord like a point on the far arc',
  us=[], uk=['G10'], nc=[], pre=['GEO-CIR-INSCRIBED','GEO-CIR-TANRADIUS'], misc='Matching the angle to the wrong segment', vis='Point on the far arc slides toward the tangent point; inscribed angle becomes the tangent–chord angle (limit view)',
  proof='Inscribed angle + tangent ⟂ diameter', vd=3, pay='Apply the hardest GCSE circle theorem with a picture', title='The Circle Theorem Students Hate', hook='Slide a point into the tangent: the angle never changes.', dur=45, s=(4,5,4,3,4,3,4), fam='Geometry That Explains Itself')
c(id='GEO-CIR-CHORDBISECT', dom='GEO', core='The perpendicular from the centre to a chord bisects it', micro='Fold the circle along the perpendicular', us=['G-C.A.2'], uk=['G10'], nc=[], pre=['GEO-CONG-ISOSCELES'],
  misc='Any line from the centre bisects a chord', vis='Isosceles triangle OAB folded on its axis', proof='RHS congruence', vd=1, pay='Find chord lengths and centre distances', title='Find the Centre of Any Circle', hook='Two chords, two perpendicular bisectors, one centre.', dur=30, s=(3,4,4,4,5,5,4), fam='Geometry That Explains Itself')
c(id='GEO-CIR-ALLSIMILAR', dom='GEO', core='All circles are similar; circumference/diameter is the same constant π', micro='π exists because every circle is a zoom of every other',
  us=['G-C.A.1'], uk=['G17'], nc=[], pre=['GEO-SIM-SCALE'], misc='π is a measured approximation like 3.14 or 22/7', vis='Circles dilated from a point; rolled-out circumference over diameter stays 3.14159…', proof='Dilation maps circle to circle; ratios preserved', vd=2,
  pay='Know why π is constant', title='Why π Is the Same for Every Circle', hook='Roll out any circle: always just over three diameters.', dur=35, s=(4,5,4,4,4,4,4), fam='Why This Formula Works')
c(id='GEO-CIR-ARCSECTOR', dom='GEO', core='Arc length and sector area are proportional to the central angle', micro='A sector is a fraction of the circle', us=['G-C.B.5'], uk=['G18','G9'], nc=['11.1'], pre=['MEN-CIR-AREA'],
  misc='Arc length uses r² or area uses 2πr', vis='Sector opening like a fan; fraction θ/360 of rim and pizza', proof='Proportionality', vd=1, pay='Compute arc length and sector area', title='Arcs and Sectors Are Just Fractions',
  hook='Open a fan a quarter: a quarter of the rim, a quarter of the pizza.', dur=30, s=(2,4,5,5,5,5,4), fam='Why This Formula Works')

# ============================== MEASURE ==============================
c(id='MEN-AREA-PARALLELOGRAM', dom='MEN', core='Area of a parallelogram = base × height', micro='Shear a rectangle: the area stays', us=['6.G.A.1'], uk=['G16'], nc=[], pre=[],
  misc='Multiplying the slanted side by the base', vis='Built (same_area_parallelogram_short): cut-and-slide, shear', proof='Dissection', vd=1, pay='Find areas of slanted shapes', title='Slant It: Same Area', hook='Built.', dur=35, s=(3,5,4,4,5,5,4), fam='Geometry That Explains Itself')
c(id='MEN-AREA-TRAPEZIUM', dom='MEN', core='Trapezium (trapezoid) area = ½(a + b)h', micro='Two trapezia make a parallelogram', us=['6.G.A.1'], uk=['G16'], nc=[], pre=['MEN-AREA-PARALLELOGRAM'],
  misc='Averaging the slanted sides', vis='A trapezium and its half-turned copy form a parallelogram (a + b) × h', proof='Dissection', vd=1, pay='Derive the formula on the spot', title='Why a Trapezium Has That Half', hook='Two copies click into one parallelogram.', dur=30, s=(2,5,4,4,5,5,3), fam='Why This Formula Works')
c(id='MEN-AREA-ABSINC', dom='MEN', core='Area of any triangle = ½ab sin C', micro='The height is b sin C', us=['G-SRT.D.9'], uk=['G23'], nc=[], pre=['TRG-RATIO-SIMILAR'],
  misc='Using any angle, not the included angle', vis='Triangle with side b hinged at C; height = b sin C as the hinge swings; area peaks at 90°', proof='Height via sine', vd=1, pay='Find areas without a height', title='The Triangle Area Formula Without a Height',
  hook='Swing one side: the area peaks at a right angle.', dur=30, s=(3,5,4,4,5,5,4), fam='One Picture, Several Rules')
c(id='MEN-CIR-AREA', dom='MEN', core='Area of a circle = πr²', micro='Unroll a circle into a triangle (or rearrange sectors)', us=['G-GMD.A.1','7.G.B.4'], uk=['G17'], nc=['11.1'], pre=['GEO-CIR-ALLSIMILAR'],
  misc='Confusing πr² and 2πr', vis='Concentric rings peel and straighten into a triangle of base 2πr and height r', proof='Limit of the dissection (G-GMD.A.1 informal argument)', vd=3, pay='Remember area vs circumference forever', title='Peel a Circle Into a Triangle',
  hook='Rings peel off a circle and straighten into a triangle.', dur=40, s=(5,5,5,5,4,3,5), fam='Why This Formula Works')
c(id='MEN-CAVALIERI', dom='MEN', core='Cavalieri\'s principle: equal cross-sections at every height give equal volumes', micro='Shear a stack of coins: same volume', us=['G-GMD.A.1','G-GMD.A.2'], uk=[], nc=[], pre=['MEN-AREA-PARALLELOGRAM'],
  misc='Slanted solids have different volumes', vis='Coin stack sheared; slices match', proof='Cavalieri (informal argument per CCSS)', vd=3, pay='Compare volumes by slicing', title='Lean the Stack: Same Volume', hook='Push a stack of coins sideways.', dur=30, s=(3,5,4,3,4,3,4), fam='One Picture, Several Rules')
c(id='MEN-VOL-PRISM', dom='MEN', core='Prism volume = cross-section area × length', micro='Volume is area slid along a length', us=['G-GMD.A.3'], uk=['G16'], nc=['12.3'], pre=[],
  misc='Multiplying edge lengths of non-rectangular prisms', vis='A cross-section extruded', proof='Cavalieri / unit cubes', vd=2, pay='Find any prism volume', title='Every Prism Volume in One Move', hook='A shape slides and leaves a solid behind.', dur=30, s=(2,4,4,5,5,4,3), fam='Why This Formula Works')
c(id='MEN-VOL-CONE', dom='MEN', core='Pyramid/cone volume = ⅓ × base × height', micro='Three pyramids fill a cube', us=['G-GMD.A.1','G-GMD.A.3','8.G.C.9'], uk=['G17'], nc=['12.3'], pre=['MEN-VOL-PRISM','MEN-CAVALIERI'],
  misc='Pyramid = ½ prism', vis='Cube split into three congruent square pyramids; then Cavalieri to any base', proof='Cube dissection + Cavalieri', vd=4, pay='Know where ⅓ comes from', title='Where the One-Third Comes From',
  hook='A cube splits into three identical pyramids.', dur=40, s=(5,5,5,5,4,2,5), fam='Why This Formula Works')
c(id='MEN-VOL-SPHERE', dom='MEN', core='Sphere volume = ⁴⁄₃πr³ = ⅔ of the circumscribed cylinder', micro='Hemisphere = cylinder − cone (Archimedes)', us=['G-GMD.A.3','G-GMD.A.2','8.G.C.9'], uk=['G17'], nc=['12.3'], pre=['MEN-VOL-CONE','MEN-CAVALIERI'],
  misc='Sphere volume formula is unrelated to other solids', vis='Slices at height h: hemisphere disc π(r² − h²) = cylinder disc πr² − cone disc πh²', proof='Cavalieri (Archimedes)', vd=4, pay='Derive 4/3 πr³ from a cylinder and a cone',
  title='Why a Ball Is ⅔ of Its Cylinder', hook='A ball, a cone and a cylinder: slice them all at the same height.', dur=50, s=(5,5,4,4,3,2,5), fam='One Picture, Several Rules')
c(id='MEN-SA-SPHERE', dom='MEN', core='Sphere surface area = 4πr² = curved surface of the circumscribed cylinder', micro='A ball\'s skin equals four of its shadows',
  us=[], uk=['G17'], nc=['12.2'], pre=['MEN-CIR-AREA'], misc='Surface area = πr² or 2πr²', vis='Horizontal projection onto the cylinder preserves area (Archimedes hat-box)', proof='Archimedes\' hat-box theorem', vd=4, pay='Remember 4πr² as 4 great circles',
  title='A Ball Is Covered by Four of Its Shadows', hook='Peel a ball; the skin covers exactly four of its circles.', dur=45, s=(5,4,4,4,3,2,4), fam='Why This Formula Works')
c(id='MEN-SA-CONE', dom='MEN', core='Curved surface of a cone = πrl', micro='Unroll a cone into a sector', us=[], uk=['G17'], nc=['12.2'], pre=['GEO-CIR-ARCSECTOR'],
  misc='Using the vertical height instead of the slant height', vis='Cone unrolls into a sector of radius l and arc 2πr; fraction r/l of a circle of radius l', proof='Sector area = (arc/circumference) × πl²', vd=3, pay='Derive πrl', title='Unroll a Cone',
  hook='A party hat unrolls flat.', dur=35, s=(4,5,4,3,5,3,4), fam='Why This Formula Works')
c(id='MEN-UNITS-AREA', dom='MEN', core='1 m² = 10 000 cm² (area conversions square the factor)', micro='A square metre holds ten thousand square centimetres', us=['N-Q.A.1'], uk=['N13','R1','G14'], nc=[], pre=['RAT-SCALE-AREAVOL'],
  misc='1 m² = 100 cm²', vis='A 1 m square gridded into 100 × 100 tiny squares', proof='(100 cm)² = 10 000 cm²', vd=1, pay='Convert area and volume units', title='How Many cm² in a m²?', hook='"A square metre is not 100 square centimetres."', dur=25, s=(4,4,4,4,5,5,3), fam='Maths That Looks Wrong')

# ============================== TRIGONOMETRY ==============================
c(id='TRG-RATIO-SIMILAR', dom='TRG', core='Trig ratios depend only on the angle, because all right triangles with that angle are similar', micro='sin 30° is the same for every size of triangle',
  us=['G-SRT.C.6'], uk=['G20','R12'], nc=['8.2'], pre=['GEO-SIM-AA'], misc='Bigger triangle, bigger sine', vis='Right triangles with angle 30° zooming; opposite/hypotenuse readout fixed at 0.5', proof='AA similarity', vd=1,
  pay='Understand what sin, cos, tan are', title='Why sin 30° Never Changes', hook='Triangles grow and shrink; one number never moves.', dur=30, s=(3,5,5,5,5,5,5), fam='One Picture, Several Rules')
c(id='TRG-EXACT-3060', dom='TRG', core='sin 30° = ½, sin 60° = √3/2, tan 60° = √3 (half an equilateral triangle)', micro='Cut an equilateral triangle in half',
  us=['F-TF.A.3'], uk=['G21'], nc=['8.3'], pre=['TRG-RATIO-SIMILAR','GEO-PYTH-REARRANGE'], misc='Exact values must be memorised', vis='Equilateral triangle side 2 cut by its altitude: sides 1, √3, 2', proof='Symmetry + Pythagoras', vd=1,
  pay='Rebuild the 30/60 values in seconds', title='Why sin 30° Is Exactly One Half', hook='Cut a triangle in half and sin 30 falls out.', dur=30, s=(3,5,5,5,5,5,4), fam='Why This Formula Works')
c(id='TRG-EXACT-45', dom='TRG', core='sin 45° = cos 45° = √2/2, tan 45° = 1', micro='Cut a square on its diagonal', us=['F-TF.A.3'], uk=['G21'], nc=['8.3'], pre=['TRG-EXACT-3060'],
  misc='sin 45° = ½', vis='Unit square diagonal √2', proof='Pythagoras', vd=1, pay='Rebuild 45° values', title='The Whole Trig Table From Two Cuts', hook='Two cuts, one table.', dur=35, s=(3,5,4,5,5,5,4), fam='Why This Formula Works')
c(id='TRG-COMPLEMENT', dom='TRG', core='sin θ = cos(90° − θ)', micro='Look at the same triangle from the other corner', us=['G-SRT.C.7'], uk=[], nc=[], pre=['TRG-RATIO-SIMILAR'],
  misc='The "co" in cosine is arbitrary', vis='Right triangle; viewpoint switches corners; opposite becomes adjacent', proof='Angle sum: the other acute angle is 90° − θ', vd=1, pay='Swap sin and cos of complementary angles', title='What the "Co" in Cosine Means',
  hook='Same triangle, other corner: sine becomes cosine.', dur=30, s=(4,5,4,3,5,5,4), fam='One Picture, Several Rules')
c(id='TRG-PYTHID', dom='TRG', core='sin²θ + cos²θ = 1', micro='Pythagoras on a ladder of length 1', us=['F-TF.C.8'], uk=[], nc=['8.4'], pre=['GEO-PYTH-REARRANGE','TRG-RATIO-SIMILAR'],
  misc='sin²θ means sin(θ²)', vis='Unit hypotenuse; squares on legs sin θ and cos θ resizing while total stays 1', proof='Pythagoras on the unit triangle / unit circle', vd=1, pay='Use and prove the identity', title='Why sin² + cos² Is Always 1',
  hook='One square grows, one shrinks; together always 1.', dur=30, s=(3,5,4,3,5,5,4), fam='One Picture, Several Rules')
c(id='TRG-SINERULE', dom='TRG', core='a / sin A = b / sin B = c / sin C = 2R', micro='Every side is the diameter times the sine of its opposite angle',
  us=['G-SRT.D.10','G-SRT.D.11'], uk=['G22'], nc=[], pre=['GEO-CIR-INSCRIBED','GEO-CIR-THALES','TRG-RATIO-SIMILAR'], misc='The sine rule is a separate fact to memorise', vis='Circumcircle; slide a vertex along the arc (same angle) until the triangle has a diameter side: Thales gives a = 2R sin A',
  proof='Inscribed angle + Thales', vd=2, pay='Apply the sine rule and know why the ratios match', title='The Sine Rule Is Hiding in a Circle',
  hook='Slide a corner along the circle until one side is a diameter.', dur=45, s=(4,5,5,4,4,4,5), fam='One Picture, Several Rules')
c(id='TRG-COSINERULE', dom='TRG', core='c² = a² + b² − 2ab cos C', micro='Pythagoras with a correction for the angle', us=['G-SRT.D.10'], uk=['G22'], nc=[], pre=['GEO-PYTH-REARRANGE','TRG-RATIO-SIMILAR'],
  misc='The minus sign is arbitrary; forgetting it vanishes at 90°', vis='Opening the angle C from 90°: the c² square grows/shrinks; correction rectangles ab cos C on each side', proof='Drop the altitude; Pythagoras on both parts', vd=3,
  pay='Apply the cosine rule; see Pythagoras as its 90° case', title='Pythagoras for Every Triangle', hook='Open the right angle: the big square grows by two rectangles.', dur=45, s=(4,5,5,4,4,3,5), fam='One Picture, Several Rules')
c(id='TRG-ELEVATION', dom='TRG', core='Heights and distances using tan (angle of elevation/depression)', micro='Height = distance × tan θ',
  us=['G-SRT.C.8'], uk=['G20'], nc=['9.1'], pre=['TRG-RATIO-SIMILAR'], misc='Elevation measured from the vertical; depression placed at the wrong vertex', vis='Shadow of a tower at 45° equals the tower height; then 60°', proof='tan definition; alternate angles for depression', vd=2,
  pay='Solve height problems', title='A Shadow as Tall as the Tower', hook='At 45°, the shadow is exactly as tall as the tower.', dur=35, s=(3,4,4,4,5,4,3), fam='Why This Formula Works')
c(id='TRG-UNITCIRCLE', dom='TRG', core='Extending sin and cos to all angles via the unit circle', micro='sin of 150° is the height of a point', us=['F-TF.A.2'], uk=['A12'], nc=[], pre=['TRG-RATIO-SIMILAR'],
  misc='sin of an obtuse angle is undefined or negative', vis='Point on the unit circle; height and width as sin and cos', proof='Definition', vd=2, pay='Find sin/cos of any angle', title='How sin Works Past 90°', hook='A point goes round: its height is the sine.', dur=35, s=(3,5,4,4,5,4,5), fam='One Picture, Several Rules')
c(id='TRG-TAN-UNDEF', dom='TRG', core='tan 90° is undefined', micro='At 90° the ray is parallel to the tangent line', us=['F-TF.A.2'], uk=['G21'], nc=['8.3'], pre=['TRG-UNITCIRCLE'],
  misc='tan 90° = ∞', vis='Ray hits the tangent line x = 1 at height tan θ; at 90° it never hits', proof='cos 90° = 0', vd=2, pay='Know why tan 90° has no value', title='Why tan 90° Has No Value', hook='A ray chases a line and never catches it.', dur=30, s=(4,5,3,4,5,4,4), fam='Maths That Looks Wrong')

# ============================== STATISTICS ==============================
c(id='STA-MEAN-BALANCE', dom='STA', core='The mean is the balance point of the data', micro='Deviations below the mean cancel deviations above',
  us=['S-ID.A.2','6.SP.A.3'], uk=['S4'], nc=['13.2'], pre=[], misc='The mean is the middle value', vis='Data as weights on a beam; fulcrum slides to balance', proof='Σ(xᵢ − x̄) = 0', vd=1,
  pay='Interpret the mean physically; spot the effect of outliers', title='The Mean Is Where Data Balances', hook='A beam of data tips until the pivot finds the mean.', dur=30, s=(3,5,4,5,5,5,4), fam='One Picture, Several Rules')
c(id='STA-MEDIAN-OUTLIER', dom='STA', core='The median resists outliers; the mean does not', micro='One billionaire moves the mean, not the median',
  us=['S-ID.A.3'], uk=['S4'], nc=['13.4'], pre=['STA-MEAN-BALANCE'], misc='Mean is always the best average', vis='Balance beam with one weight sliding far out: fulcrum chases it, the median marker barely moves', proof='Order statistic vs linear', vd=1,
  pay='Choose the right average', title='Why the Average Salary Lies', hook='One far-away weight drags the balance point.', dur=30, s=(5,5,4,5,5,5,4), fam='Maths That Looks Wrong')
c(id='STA-GROUPED-MEAN', dom='STA', core='Estimated mean of grouped data uses midpoints', micro='Squash each class to its midpoint', us=[], uk=['S4'], nc=['13.2'], pre=['STA-MEAN-BALANCE'],
  misc='Using class widths or upper bounds', vis='Data dots sliding to class midpoints; the mean shifts a little', proof='Approximation', vd=2, pay='Estimate means from tables and know why it\'s an estimate', title='Why Grouped Means Are Estimates', hook='Dots collapse to midpoints and the mean barely moves.', dur=35, s=(2,4,4,3,4,4,3), fam='Why This Formula Works')
c(id='STA-GROUPED-MEDIAN', dom='STA', core='Median of grouped data by linear interpolation: l + ((n/2 − cf)/f)h', micro='Walk into the median class proportionally', us=[], uk=['S3'], nc=['13.4'], pre=['STA-MEDIAN-OUTLIER'],
  misc='Using the median class midpoint', vis='Cumulative frequency graph; walking up to n/2 and across', proof='Uniform-within-class assumption', vd=2, pay='Compute the grouped median and know its assumption', title='The Grouped Median Formula Explained', hook='A cumulative curve and a halfway line.', dur=40, s=(2,4,4,2,4,4,3), fam='Why This Formula Works')
c(id='STA-HISTOGRAM', dom='STA', core='In a histogram, area (not height) represents frequency; frequency density = f / width', micro='Wider bars must be shorter', us=['S-ID.A.1'], uk=['S3'], nc=[], pre=[],
  misc='Bar height = frequency with unequal widths', vis='Equal-count blocks rearranged into wider-shorter bars', proof='Definition of frequency density', vd=1, pay='Read and draw unequal-width histograms', title='Why Histograms Use Area',
  hook='Two bars, same count, different heights.', dur=30, s=(3,4,5,4,5,5,3), fam='Maths That Looks Wrong')
c(id='STA-BOXPLOT', dom='STA', core='Quartiles and box plots summarise spread', micro='Cut the sorted data into four equal-count pieces', us=['S-ID.A.1','S-ID.A.2'], uk=['S4','S3'], nc=[], pre=['STA-MEDIAN-OUTLIER'],
  misc='Wider box section has more data', vis='Sorted dots grouped into four equal groups; box drawn over them', proof='Definition', vd=1, pay='Read box plots correctly', title='The Box Plot Trap', hook='A long whisker and a short one hold the same number of people.', dur=30, s=(4,4,4,5,5,5,3), fam='Maths That Looks Wrong')
c(id='STA-SD', dom='STA', core='Standard deviation measures typical distance from the mean', micro='How far is a typical point from the balance point?', us=['S-ID.A.2'], uk=[], nc=[], pre=['STA-MEAN-BALANCE'],
  misc='SD is the range divided by something / the average of deviations (which is 0)', vis='Squares on each deviation; average square; side of that square', proof='Definition', vd=2, pay='Interpret SD', title='Why Standard Deviation Uses Squares', hook='The deviations cancel to zero, so square them.', dur=40, s=(3,4,4,3,4,4,3), fam='Why This Formula Works')
c(id='STA-CORRCAUSE', dom='STA', core='Correlation does not imply causation; extrapolation is risky', micro='Ice cream does not cause drowning', us=['S-ID.C.9','S-ID.B.6','S-ID.C.8'], uk=['S6'], nc=[], pre=[],
  misc='A strong correlation proves cause', vis='Two rising graphs; a hidden third variable (temperature) revealed underneath', proof='Confounding (conceptual)', vd=2, pay='Read data claims critically', title='Ice Cream Doesn\'t Cause Drowning',
  hook='Two graphs rise together; a third one explains both.', dur=35, s=(5,4,4,5,5,4,3), fam='Maths That Looks Wrong')
c(id='STA-NORMAL', dom='STA', core='Normal distribution and the 68–95–99.7 rule', micro='Most data sits within two standard deviations', us=['S-ID.A.4'], uk=[], nc=[], pre=['STA-SD'],
  misc='Every data set is normal', vis='Galton board filling a bell curve', proof='Empirical rule for the normal distribution', vd=3, pay='Estimate percentages under a normal curve', title='Why Data Piles Into a Bell', hook='Balls bounce and stack into a bell.', dur=40, s=(4,5,3,3,4,3,3), fam='One Picture, Several Rules')
c(id='STA-SAMPLING', dom='STA', core='Samples, bias and representativeness', micro='A biased sample answers the wrong question', us=['S-IC.A.1','S-IC.B.3','S-IC.B.4'], uk=['S1','S5'], nc=[], pre=[],
  misc='Bigger samples fix bias', vis='Population of dots; a convenient sample vs a random one', proof='Conceptual', vd=2, pay='Spot sampling bias', title='A Million Votes Can Still Be Wrong', hook='The bigger poll got it wrong.', dur=35, s=(4,3,4,4,4,4,3), fam='Maths That Looks Wrong')

# ============================== PROBABILITY ==============================
c(id='PRB-EQUALLIKELY', dom='PRB', core='P(event) = favourable / total for equally likely outcomes', micro='Count outcomes only when they\'re equally likely', us=['S-CP.A.1','7.SP.C.7'], uk=['P3','P7'], nc=['14.1'], pre=[],
  misc='Outcomes listed are always equally likely (e.g. 0, 1, 2 heads)', vis='Two coins: HH, HT, TH, TT vs the false three outcomes', proof='Classical probability', vd=1, pay='List sample spaces correctly', title='Why One Head Is Twice as Likely', hook='"0, 1 or 2 heads: one third each?" Four outcomes appear.', dur=30, s=(4,4,5,5,5,5,4), fam='Maths That Looks Wrong')
c(id='PRB-TWODICE', dom='PRB', core='Sum of two dice: 7 is most likely (6/36)', micro='The grid of 36 outcomes has a diagonal of sevens', us=['S-CP.A.1','7.SP.C.8'], uk=['P7'], nc=['14.1'], pre=['PRB-EQUALLIKELY'],
  misc='All sums 2–12 are equally likely', vis='6×6 grid; diagonals coloured by sum', proof='Counting', vd=1, pay='Build sample-space grids', title='Why 7 Is the Luckiest Dice Total', hook='A 6-by-6 grid lights up its longest diagonal.', dur=30, s=(4,5,4,5,5,5,4), fam='One Picture, Several Rules')
c(id='PRB-COMPLEMENT', dom='PRB', core='P(not A) = 1 − P(A)', micro='At least one six: count the misses', us=['S-CP.A.1'], uk=['P4'], nc=['14.1'], pre=['PRB-EQUALLIKELY'],
  misc='P(at least one six in 6 rolls) = 1', vis='Probability bar of misses shrinking (5/6)ⁿ; the complement grows', proof='Exhaustive mutually exclusive events', vd=1, pay='Use the complement for "at least one" problems', title='Roll 6 Dice: Is a Six Guaranteed?', hook='Six dice, six chances: a six is not certain.', dur=30, s=(5,4,4,5,5,5,4), fam='Maths That Looks Wrong')
c(id='PRB-TREE', dom='PRB', core='Multiply along branches for "and"; add across outcomes for "or"', micro='A tree is a rectangle cut twice', us=['S-CP.A.2','S-CP.B.8'], uk=['P8'], nc=[], pre=['PRB-EQUALLIKELY'],
  misc='Adding along branches', vis='Unit square cut by first event then second: areas = products', proof='Multiplication rule', vd=1, pay='Use trees and area models', title='Why Tree Diagrams Multiply', hook='A square splits twice; each piece is a product.', dur=30, s=(3,5,5,4,5,5,4), fam='One Picture, Several Rules')
c(id='PRB-CONDITIONAL', dom='PRB', core='P(A | B) = P(A and B) / P(B)', micro='Conditioning shrinks the world to B', us=['S-CP.A.3','S-CP.A.5','S-CP.B.6'], uk=['P9'], nc=[], pre=['PRB-TREE'],
  misc='P(A|B) = P(B|A) (e.g. medical tests)', vis='Area model; zoom into B; the A part\'s share of B', proof='Definition', vd=2, pay='Solve two-way-table conditional problems; avoid the test-result fallacy', title='A 99% Accurate Test Can Be Wrong Most of the Time',
  hook='A positive test, and you\'re probably still healthy.', dur=45, s=(5,5,5,4,4,4,4), fam='Maths That Looks Wrong')
c(id='PRB-GAMBLER', dom='PRB', core='Independent events: past outcomes don\'t change future probabilities', micro='After 5 heads, a fair coin is still 50/50', us=['S-CP.A.2'], uk=['P8','P5'], nc=[], pre=['PRB-TREE'],
  misc='The gambler\'s fallacy: tails is "due"', vis='Tree after 5 heads: the next branch is still split evenly; simulation of streaks', proof='Independence', vd=1, pay='Recognise independence', title='Tails Isn\'t Due', hook='Five heads in a row. Next flip?', dur=30, s=(5,3,4,4,5,5,3), fam='Maths That Looks Wrong')
c(id='PRB-RELFREQ', dom='PRB', core='Relative frequency approaches probability as trials increase', micro='Wobbly at first, steady later', us=['S-IC.A.2','7.SP.C.6'], uk=['P5','P1','P2'], nc=[], pre=['PRB-EQUALLIKELY'],
  misc='Small samples should match the probability', vis='Running proportion of heads settling toward 0.5', proof='Law of large numbers (statement)', vd=1, pay='Interpret experimental probability', title='Why 10 Flips Can Lie', hook='Ten flips: 7 heads. A thousand flips: almost exactly half.', dur=30, s=(3,4,4,4,5,5,3), fam='Maths That Looks Wrong')
c(id='PRB-VENN-ADD', dom='PRB', core='P(A or B) = P(A) + P(B) − P(A and B)', micro='Don\'t count the overlap twice', us=['S-CP.B.7'], uk=['P6','P9'], nc=[], pre=['PRB-EQUALLIKELY'],
  misc='Adding probabilities of overlapping events', vis='Venn circles; overlap highlighted twice then once', proof='Inclusion–exclusion', vd=1, pay='Use the addition rule', title='The Overlap You Counted Twice', hook='Two circles; one region counted twice.', dur=30, s=(3,4,4,5,5,5,3), fam='Why This Formula Works')
c(id='PRB-MONTYHALL', dom='PRB', core='Monty Hall: switching wins 2/3', micro='The host\'s choice carries information', us=['S-CP.B.6'], uk=['P9'], nc=[], pre=['PRB-CONDITIONAL'],
  misc='It\'s 50/50 after a door opens', vis='100-door version; host opens 98', proof='Conditional probability', vd=2, pay='See information change probability', title='Why You Should Switch Doors', hook='100 doors; the host opens 98.', dur=45, s=(5,4,3,3,4,4,3), fam='Maths That Looks Wrong')

# ============================== GAP-CLOSING CONCEPTS (coverage report, 2026-10-31) ==============================
# Foundational objectives with low hook potential are kept here so that coverage is complete. Most land in
# Priority C or Alternative format: plan them inside families or long-form lessons, not as standalone Shorts.
c(id='NUM-DEC-ORDER', dom='NUM', core='Comparing decimals by place value', micro='0.5 is bigger than 0.45, even though it is shorter', us=['5.NBT.A.3'], uk=['N1'], nc=[], pre=[],
  misc='Longer decimals are bigger ("0.45 > 0.5")', vis='Two decimals as lengths on a zooming number line', proof='Place value', vd=1, pay='Order decimals correctly',
  title='Is 0.45 Bigger Than 0.5?', hook='"Longer is not bigger." Two bars, the shorter number wins.', dur=25, s=(4,4,4,3,5,5,2), fam='Maths That Looks Wrong')
c(id='NUM-ORDER-OPS', dom='NUM', core='Order of operations is a convention for reading expressions', micro='Why multiplication goes before addition (and where notation is ambiguous)',
  us=['6.EE.A.2'], uk=['N3'], nc=[], pre=[], misc='Strict left-to-right; or that the viral "8 ÷ 2(2 + 2)" has one true answer', vis='Expression tree: operations as a building whose top floors run first',
  proof='Convention, not theorem (say so)', vd=2, pay='Evaluate expressions; spot ambiguous notation', title='The Viral Maths Fight, Settled Honestly',
  hook='"8 ÷ 2(2 + 2): 16 or 1?" The honest answer is about notation.', dur=40, s=(5,3,3,4,4,4,2), fam='Maths That Looks Wrong')
c(id='NUM-MODEL-ACCURACY', dom='NUM', core='Estimating and choosing an appropriate level of accuracy', micro='Estimate first: 4.9 × 21 is about 100', us=['N-Q.A.2','N-Q.A.3'], uk=['N14'], nc=[], pre=[],
  misc='More decimal places means more accurate', vis='Rounded rectangle vs exact rectangle nearly coincide', proof='Error bounds', vd=1, pay='Check calculator answers by estimation', title='Estimate Before You Calculate',
  hook='A calculator says 1029. Your estimate says 100. One is wrong.', dur=25, s=(2,3,4,4,5,5,2), fam='Why This Formula Works')
c(id='ALG-EXP-INTERPRET', dom='ALG', core='Reading the structure of expressions (terms, factors, coefficients, notation)', micro='Every part of P(1 + r)ⁿ has a job',
  us=['A-SSE.A.1'], uk=['A1','A3'], nc=[], pre=[], misc='Treating 3y and y³, or terms and factors, as the same', vis='Expression parts lighting up with their meanings',
  proof='Definitions', vd=1, pay='Read expressions as stories', title='What Each Part of a Formula Means', hook='One formula, every piece labelled.', dur=30, s=(2,3,4,5,5,5,2), fam='Algebra You Can See')
c(id='ALG-EQ-MODEL', dom='ALG', core='Creating equations and constraints from contexts; mathematical modelling', micro='Turn a sentence into an equation', us=['A-CED.A.1','A-CED.A.3'], uk=['A21','A2'], nc=['4.2','A2.2','A2.3','A2.4'], pre=['ALG-EQ-BALANCE'],
  misc='Writing the relationship backwards (6S = P for "six students per professor")', vis='Words morphing into symbols, quantity by quantity', proof='Modelling (no theorem)', vd=2, pay='Set up equations from word problems',
  title='The Students-and-Professors Trap', hook='"Six students for every professor": most people write 6S = P.', dur=35, s=(4,3,4,4,4,4,3), fam='Maths That Looks Wrong')
c(id='ALG-EQ-REARRANGE', dom='ALG', core='Rearranging formulae to change the subject', micro='Undo the operations in reverse order', us=['A-CED.A.4'], uk=['A5'], nc=[], pre=['ALG-EQ-BALANCE'],
  misc='Moving terms without inverse operations', vis='Function machine for the formula run backwards', proof='Inverse operations preserve equality', vd=1, pay='Change the subject of any formula',
  title='Run the Formula Backwards', hook='A formula machine runs in reverse.', dur=30, s=(2,4,4,5,5,5,2), fam='Algebra You Can See')
c(id='ALG-EQ-EXTRANEOUS', dom='ALG', core='Squaring both sides (or multiplying by an expression) can create extraneous solutions', micro='Squaring can invent fake answers',
  us=['A-REI.A.2'], uk=[], nc=[], pre=['ALG-EQ-BALANCE'], misc='Every solution of the transformed equation solves the original', vis='Graphs of √(x + 2) and x: one crossing; their squares cross twice',
  proof='Squaring is not one-to-one: a² = b² ⇔ a = ±b', vd=2, pay='Always check radical-equation answers', title='The Answer That Isn\'t an Answer',
  hook='"Solve √(x + 2) = x: you get 2 and −1. Only one is real."', dur=35, s=(5,5,4,3,5,4,3), fam='Maths That Looks Wrong')
c(id='FUN-GRAPH-SOLUTIONSET', dom='FUN', core='The graph of an equation is the set of all its solutions', micro='A line is every answer at once', us=['A-REI.D.10'], uk=['A9'], nc=['3.2'], pre=[],
  misc='A graph is a picture, not a list of solutions', vis='Random points tested against x + y = 5; the true ones line up into the graph', proof='Definition of a graph', vd=1, pay='Read graphs as solution sets',
  title='A Graph Is Every Answer at Once', hook='Thousands of points; the correct ones line up.', dur=30, s=(4,5,4,5,5,5,3), fam='One Picture, Several Rules')
c(id='FUN-GRAPH-FEATURES', dom='FUN', core='Interpreting key features of graphs (intercepts, max/min, increasing, domain) and comparing representations', micro='Read the story a graph tells',
  us=['F-IF.B.4','F-IF.B.5','F-IF.C.9','8.F.A.2','8.F.B.5'], uk=['A14'], nc=[], pre=['FUN-FUNC-NOTATION'], misc='Reading a distance–time graph as a picture of the road', vis='A journey and its graph built together', proof='Interpretation', vd=2,
  pay='Interpret graphs in context', title='The Graph Is Not the Road', hook='A car drives up a hill; the graph does something else.', dur=35, s=(3,4,4,5,4,4,3), fam='Maths That Looks Wrong')
c(id='FUN-FUNC-BUILD', dom='FUN', core='Writing and combining functions from contexts', micro='Build a function from a situation', us=['F-BF.A.1'], uk=['A21'], nc=[], pre=['FUN-FUNC-NOTATION'],
  misc='Writing a single number instead of a rule', vis='Context quantities feeding a machine', proof='Modelling', vd=2, pay='Write functions for situations', title='From Situation to Function', hook='A taxi meter becomes a function.', dur=0, s=(2,3,4,5,3,4,2), fam='Algebra You Can See')
c(id='FUN-LOG-SOLVE', dom='FUN', core='Logarithms solve exponential equations: if bˣ = c then x = log_b c', micro='A logarithm answers "which power?"', us=['F-LE.A.4'], uk=[], nc=[], pre=['NUM-COMPOUND'],
  misc='log is a number, not an operation; log(a + b) = log a + log b', vis='Doubling bars counted: how many doublings reach 1000? (≈ 9.97)', proof='Inverse of the exponential', vd=2, pay='Solve exponential equations',
  title='A Logarithm Counts Doublings', hook='How many doublings from 1 to 1000? Not a whole number.', dur=35, s=(4,4,4,3,4,4,4), fam='Why This Formula Works')
c(id='FUN-TRIG-MODEL', dom='FUN', core='Trigonometric functions model periodic phenomena (amplitude, period, midline)', micro='A Ferris wheel is a sine wave with three dials', us=['F-TF.B.5'], uk=[], nc=[], pre=['FUN-TRIG-GRAPHS'],
  misc='Amplitude = maximum height', vis='Ferris wheel height trace with amplitude, midline and period dials', proof='Transformations of sine', vd=2, pay='Write periodic models', title='Three Dials Make Any Wave', hook='A Ferris wheel draws its own sine wave.', dur=35, s=(3,5,4,3,5,4,4), fam='One Picture, Several Rules')
c(id='FUN-GRAPH-PARABOLAFOCUS', dom='FUN', core='A parabola is the set of points equidistant from a focus and a directrix', micro='Every point on a parabola is as far from a dot as from a line',
  us=['G-GPE.A.2'], uk=[], nc=[], pre=['FUN-COORD-DISTANCE'], misc='A parabola is just "a U shape"', vis='Two equal distances from a moving point; reflection to the focus (satellite dish)', proof='Distance equation simplifies to y = x²/(4p)', vd=2,
  pay='Derive a parabola\'s equation; see why dishes focus signals', title='Why Satellite Dishes Are Parabolas', hook='Every point is exactly as far from the dot as from the line.', dur=40, s=(5,5,4,3,4,4,4), fam='Geometry That Explains Itself')
c(id='GEO-DEF-PRECISE', dom='GEO', core='Precise definitions and conventional notation (angle, circle, perpendicular, parallel, segment)', micro='A circle is all points at one distance from a centre',
  us=['G-CO.A.1'], uk=['G1'], nc=['A1.2'], pre=[], misc='Definitions by picture rather than property', vis='Points at distance r lighting up into a circle', proof='Definitions', vd=1, pay='Use precise vocabulary in proofs', title='What Exactly Is a Circle?',
  hook='Every point exactly 3 away from one dot.', dur=0, s=(2,3,3,4,4,5,2), fam='Geometry That Explains Itself')
c(id='GEO-TRF-SYMMETRY', dom='GEO', core='Rotations and reflections that map a polygon onto itself', micro='A rectangle has only 2 mirror lines', us=['G-CO.A.3'], uk=['G7','G8'], nc=[], pre=['GEO-TRF-RIGID'],
  misc='A rectangle has 4 lines of symmetry (its diagonals)', vis='A rectangle folded on its diagonal: it does not land on itself', proof='Isometries of the polygon', vd=2, pay='Count symmetries correctly', title='A Rectangle Has Only 2 Mirrors',
  hook='Fold a rectangle along its diagonal: it doesn\'t match.', dur=30, s=(4,5,3,4,5,4,3), fam='Maths That Looks Wrong')
c(id='GEO-CONSTRUCT-BISECT', dom='GEO', core='Compass constructions (perpendicular bisector, angle bisector) and loci', micro='The construction works because equal arcs mean equal distances',
  us=['G-CO.D.12'], uk=['G2'], nc=[], pre=['GEO-CONG-CRITERIA'], misc='Constructions are recipes with no reason', vis='Two equal-radius arcs; their crossing points are equidistant from both ends; the rhombus', proof='Points equidistant from A and B lie on the perpendicular bisector (SSS)', vd=2,
  pay='Construct and justify bisectors; solve loci problems', title='Why the Compass Trick Works', hook='Two arcs, two crossings, one perfect perpendicular.', dur=35, s=(3,4,4,4,5,4,3), fam='Geometry That Explains Itself')
c(id='GEO-CONSTRUCT-HEXAGON', dom='GEO', core='Regular hexagon inscribed in a circle: the radius steps around exactly 6 times', micro='A circle\'s radius fits exactly six times around it as chords',
  us=['G-CO.D.13'], uk=['G2'], nc=[], pre=['GEO-CONG-ISOSCELES'], misc='Confusing chord steps with arc length (2π ≈ 6.28)', vis='Compass stepping the radius around the rim: six equilateral triangles', proof='Six equilateral triangles at the centre (60° each)', vd=1,
  pay='Construct a hexagon; know why it closes exactly', title='The Radius Fits Exactly 6 Times', hook='Step the radius around the circle: it closes exactly at six.', dur=30, s=(5,5,3,3,5,5,4), fam='Geometry That Explains Itself')
c(id='GEO-BEARINGS', dom='GEO', core='Bearings and scale drawings', micro='Bearings are clockwise from north, three digits', us=[], uk=['G15'], nc=[], pre=['GEO-ANG-PARALLEL'],
  misc='Measuring anticlockwise or from east; back-bearing confusion', vis='Compass rose; back bearing = bearing ± 180° via parallel north lines', proof='Co-interior angles', vd=1, pay='Find bearings and back bearings', title='The Back-Bearing Rule',
  hook='Go there on 060°. The way home is not 060°.', dur=30, s=(3,4,4,3,5,5,2), fam='Why This Formula Works')
c(id='GEO-VECTOR-PROOF', dom='GEO', core='Vector arithmetic and vector proofs (column vectors, scalar multiples, collinearity)', micro='Two vectors prove the midpoint theorem in one line',
  us=['N-VM.A.1'], uk=['G24','G25'], nc=[], pre=['GEO-TRI-MIDPOINT'], misc='Equal vectors must start at the same point', vis='Arrows a and b; midpoints; MN = ½(b − a) parallel to AB', proof='Vector algebra', vd=2, pay='Write short vector proofs', title='The Shortest Proof in Geometry',
  hook='Two arrows, one line of algebra, a whole theorem.', dur=35, s=(3,4,4,3,4,4,4), fam='One Picture, Several Rules')
c(id='MEN-CROSS-SECTION', dom='MEN', core='Cross-sections of 3D solids; properties of faces, edges, vertices; plans and elevations', micro='Slice a cube the right way and you get a hexagon',
  us=['G-GMD.B.4'], uk=['G12','G13'], nc=[], pre=[], misc='A cube\'s cross-sections are always squares or rectangles', vis='A plane through the midpoints of six edges cuts a regular hexagon', proof='The six midpoints are coplanar and equidistant from the centre', vd=4,
  pay='Visualise slices of solids', title='There\'s a Hexagon Inside Every Cube', hook='Slice a cube: out comes a perfect hexagon.', dur=35, s=(5,5,3,4,5,3,4), fam='Geometry That Explains Itself')
c(id='MEN-DESIGN-CAN', dom='MEN', core='Geometric design and optimisation (e.g. the can that uses least metal for its volume)', micro='The cheapest can is as tall as it is wide',
  us=['G-MG.A.3'], uk=[], nc=['12.2'], pre=['MEN-VOL-PRISM'], misc='Real cans are optimal', vis='Can shapes of fixed volume; surface-area readout minimised at h = 2r', proof='Calculus (or numerical search at this level)', vd=3, pay='Use geometry for design decisions', title='Why Soda Cans Aren\'t the Cheapest Shape',
  hook='Same drink, less metal: the best can is square from the side.', dur=0, s=(4,4,3,3,2,3,3), fam='Why This Formula Works')
c(id='RAT-PCT-MULTIPLIER', dom='RAT', core='Fractions and percentages as operators; one quantity as a fraction of another', micro='"20% off" means ×0.8',
  us=['7.RP.A.3','6.RP.A.3'], uk=['N12','R3','R6','N11'], nc=[], pre=[], misc='Percentages are things you add or subtract', vis='A bar scaled by a multiplier', proof='Percent = per hundred', vd=1, pay='Use multipliers for any percentage problem',
  title='Every Percentage Is a Multiplication', hook='"20% off" is just × 0.8.', dur=25, s=(3,4,4,4,5,5,3), fam='Why This Formula Works')
c(id='RAT-RATIO-LINEAR', dom='RAT', core='Proportional relationships are straight lines through the origin', micro='Equal ratios line up through zero', us=['7.RP.A.2','8.EE.B.5'], uk=['R8','R10','R14'], nc=[], pre=['RAT-SHARE-BAR'],
  misc='Any straight line is proportional', vis='Recipe ratios as points: they line up through (0, 0); a line with an intercept fails', proof='y = kx', vd=1, pay='Recognise proportion from graphs and tables', title='When Is a Line Proportional?',
  hook='Two straight lines; only one is proportional.', dur=25, s=(3,4,4,4,5,5,3), fam='One Picture, Several Rules')
c(id='STA-GROUPED-MODE', dom='STA', core='Mode of grouped data by interpolation formula', micro='The modal class formula leans toward the bigger neighbour', us=[], uk=[], nc=['13.3'], pre=['STA-GROUPED-MEAN'],
  misc='Taking the modal class midpoint as the mode', vis='Histogram: lines from neighbouring bar tops cross over the modal bar', proof='Linear interpolation (the crossing-lines construction)', vd=2, pay='Compute grouped mode and see why', title='The Grouped Mode Formula, Drawn',
  hook='Two crossing lines find the peak.', dur=40, s=(2,4,3,1,4,4,2), fam='Why This Formula Works')
c(id='STA-CHARTS-MISLEAD', dom='STA', core='Choosing and interpreting charts; misleading representations', micro='A cut-off axis makes a tiny change look huge', us=['S-ID.A.1','S-IC.B.6'], uk=['S2'], nc=[], pre=[],
  misc='Bar height differences read without checking the axis', vis='Same data, truncated vs full axis', proof='Proportional representation', vd=1, pay='Spot misleading charts', title='How a Graph Can Lie Without Lying',
  hook='One bar looks three times bigger. It\'s 2% bigger.', dur=30, s=(5,4,4,5,5,5,3), fam='Maths That Looks Wrong')
c(id='PRF-CONVERSE', dom='PRF', core='A theorem and its converse are different statements; negation', micro='"All squares are rectangles" does not flip',
  us=['G-CO.C.9'], uk=['A6'], nc=['A1.5','A1.6'], pre=[], misc='If a statement is true, its converse is true', vis='Venn: squares inside rectangles; the converse arrow fails', proof='Logic', vd=1, pay='Tell a theorem from its converse', title='Why Some Rules Don\'t Work Backwards',
  hook='Every square is a rectangle. Flip it: false.', dur=30, s=(4,3,4,3,5,5,4), fam='Maths That Looks Wrong')
c(id='PRF-CONJECTURE', dom='PRF', core='Patterns are conjectures until proved (deductive reasoning)', micro='1, 2, 4, 8, 16… the next one is 31',
  us=[], uk=['A6'], nc=['A1.3','A1.4'], pre=[], misc='A pattern that holds for several cases always continues', vis='Circle cut by chords between n points: regions 1, 2, 4, 8, 16, then 31 (Moser)', proof='Count regions: C(n,4) + C(n,2) + 1 (points in general position)', vd=3,
  pay='Distinguish evidence from proof', title='The Pattern That Breaks at 31', hook='1, 2, 4, 8, 16 regions… the next is not 32.', dur=40, s=(5,5,4,3,4,3,4), fam='Maths That Looks Wrong')
c(id='STA-SIMPSON', dom='STA', core='Two-way tables and association; aggregated data can reverse a trend (Simpson\'s paradox)', micro='Better in every group, worse overall',
  us=['S-ID.B.5','S-CP.A.4','S-IC.B.6'], uk=['P9','S4'], nc=[], pre=['PRB-CONDITIONAL'], misc='A trend in the total holds in every subgroup', vis='Two-way table blocks: each group\'s success bar favours A; stacked totals favour B because group sizes differ',
  proof='Weighted averages with different weights', vd=3, pay='Read two-way tables and distrust aggregated comparisons', title='Better in Every Group, Worse Overall',
  hook='Treatment A wins for men and for women, and loses overall.', dur=45, s=(5,4,4,4,4,3,3), fam='Maths That Looks Wrong')
c(id='STA-RANDOMIZE', dom='STA', core='Randomised experiments and simulation to judge whether a difference is real', micro='Shuffle the labels: could chance alone do this?',
  us=['S-IC.B.5'], uk=['S1'], nc=[], pre=['STA-SAMPLING'], misc='Any difference between groups proves the treatment works', vis='Results cards shuffled into groups many times; the observed gap vs the shuffle spread', proof='Randomisation test (simulation)', vd=3,
  pay='Judge experimental claims', title='Is the Difference Real or Luck?', hook='Shuffle the results a thousand times.', dur=0, s=(3,4,4,3,3,3,3), fam='Why This Formula Works')
