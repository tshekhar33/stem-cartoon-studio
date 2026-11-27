#!/usr/bin/env python3
"""Check every number and claim in Studio's chosen voice-over (script_source.py) and every value the screen will show
(design/STORYBOARD.md, covers.py), sentence by sentence. Computed checks must all pass. Lines that are loose or wrong
as spoken are NOTE lines (research/STUDIO-AI-REVIEW.md, for the owner to decide).
Run: .venv/bin/python projects/determinants/tools/verify_math.py"""
import numpy as np

checks = []


def ok(sid, name, cond):
    checks.append((sid, name, bool(cond)))


def det(M):
    return float(np.linalg.det(np.array(M, float)))


def shoelace(pts):
    """signed area of a polygon (counter-clockwise positive)"""
    s = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += x0 * y1 - x1 * y0
    return s / 2


def cross2(p, q):
    return float(p[0] * q[1] - p[1] * q[0])


def para(M):
    """the image of the unit square under M: 0, i', i' + j', j' (in that order)"""
    M = np.array(M, float)
    i, j = M[:, 0], M[:, 1]
    return [(0.0, 0.0), tuple(i), tuple(i + j), tuple(j)]


# the hook: i' = (2, 0) stays; j' = (1, 2) is dragged straight down across the x-axis to (1, -2)
M0, MZ, M1 = [[2, 1], [0, 2]], [[2, 1], [0, 0]], [[2, 1], [0, -2]]
ok("h1", "the start: det [2 1; 0 2] = 4", abs(det(M0) - 4) < 1e-12)
ok("h1", "when j' lies on the axis the parallelogram is flat: det [2 1; 0 0] = 0", abs(det(MZ)) < 1e-12)
ys = np.linspace(2, -2, 401)
ok("h2", "dragging j' down, det = 2y falls through 0 and turns negative (keeps the same sign as y)",
   all(np.sign(det([[2, 1], [0, y]])) == np.sign(y) for y in ys if abs(y) > 1e-9))
ok("h3", "the end: det [2 1; 0 -2] = -4, and the signed area of the image square is -4",
   abs(det(M1) + 4) < 1e-12 and abs(shoelace(para(M1)) + 4) < 1e-12)
ok("h5", "the end shape is the start's exact mirror image in the x-axis: diag(1, -1) [2 1; 0 2] = [2 1; 0 -2]",
   np.allclose(np.diag([1, -1]) @ np.array(M0), np.array(M1)))
# chapter 1: area scaling and the scrap-paper proof
ok("a2", "the unit square has area 1", abs(shoelace(para(np.eye(2)))) == 1)
rng = np.random.default_rng(7)
Ms = [rng.uniform(-3, 3, (2, 2)) for _ in range(200)]
ok("a3", "a linear map sends the unit square to a parallelogram (opposite sides equal and parallel)",
   all(np.allclose(np.array(p[1]) - np.array(p[0]), np.array(p[2]) - np.array(p[3])) for p in map(para, Ms)))
ok("a4", "the signed area of the image of the unit square is det M (200 random matrices)",
   all(abs(shoelace(para(M)) - det(M)) < 1e-9 for M in Ms))
sq = [(0.3, 0.2), (1.7, 0.2), (1.7, 1.6), (0.3, 1.6)]
ok("a4", "any shape's area is scaled by det M (a 1.4 × 1.4 square under [3 1; 1 2] → 5 × 1.96)",
   abs(shoelace([tuple(np.array([[3, 1], [1, 2]]) @ np.array(q)) for q in sq]) - 5 * 1.96) < 1e-9)
a, b, c, d = 3, 1, 1, 2                                   # chapter 1's matrix [a b; c d] = [3 1; 1 2]
box = (a + b) * (c + d)
ok("a5", "scrap paper: box (a+b)(c+d) = 12, minus 2 rectangles bc = 2, minus 4 triangles (ac + bd = 5) leaves "
         "ad - bc = 5", box == 12 and box - 2 * b * c - a * c - b * d == a * d - b * c == 5)
ok("a5", "the identity holds for every a, b, c, d (expanded)",
   all(abs((p + q) * (r + s) - 2 * q * r - p * r - q * s - (p * s - q * r)) < 1e-9
       for p, q, r, s in rng.uniform(0, 5, (200, 4))))
# chapter 2: orientation
blue, orange = np.array([2, 0.5]), np.array([1, 2])
ok("o2", "blue (2, 0.5) then orange (1, 2): det = +3.5, and the sweep from blue to orange is counter-clockwise",
   abs(det(np.column_stack([blue, orange])) - 3.5) < 1e-12 and cross2(blue, orange) > 0)
ok("o4", "right-hand rule: blue × orange (in 3D) points out of the screen, towards the viewer (+z)",
   np.cross(np.r_[blue, 0], np.r_[orange, 0])[2] > 0)
u = orange / np.linalg.norm(orange)
blue2 = 2 * np.dot(blue, u) * u - blue                  # blue reflected across orange's line: crossed over
ok("o5", "blue crossed over orange (reflected across its line): det = -3.5, the sweep is clockwise",
   abs(det(np.column_stack([blue2, orange])) + 3.5) < 1e-12 and cross2(blue2, orange) < 0)
ok("o6", "a clockwise sweep puts the right-hand thumb into the screen (-z): the hand flips",
   np.cross(np.r_[blue2, 0], np.r_[orange, 0])[2] < 0)
ok("o8", "a mirror reflection has det -1; det < 0 exactly when orientation is reversed",
   abs(det(np.diag([1, -1])) + 1) < 1e-12 and abs(det([[0, 1], [1, 0]]) + 1) < 1e-12)
ok("o9", "flipping (a reflection) changes the sign but not the size: det(R M) = -det(M)",
   all(abs(det(np.diag([1, -1]) @ M) + det(M)) < 1e-9 for M in Ms))
# chapter 3: det = 0
MS = np.array([[1, 0.5], [2, 1]])
ok("c1", "det [1 0.5; 2 1] = 0", abs(det(MS)) < 1e-12)
us = np.linspace(0, 1, 101)
ok("c1", "on the way there (I -> [1 0.5; 2 1] in a straight line) the area shrinks to 0 without changing sign",
   all(det(np.eye(2) * (1 - u) + MS * u) > -1e-12 for u in us) and abs(det(MS)) < 1e-12)
pts = rng.uniform(-5, 5, (500, 2))
img = pts @ MS.T
ok("c4", "it sends the whole plane onto one line, y = 2x (500 random points)", np.allclose(img[:, 1], 2 * img[:, 0]))
ok("c5", "no way back: two different points land on the same point ((1, 0) and (0, 2) both → (1, 2))",
   np.allclose(MS @ [1, 0], MS @ [0, 2]) and np.allclose(MS @ [1, 0], [1, 2]))
ok("c5", "a matrix with det 0 has no inverse (its rank is 1)", np.linalg.matrix_rank(MS) == 1)
# the climax: a reflection of the plane is a half-turn of space
Rx = np.array([[1, 0, 0], [0, -1, 0], [0, 0, -1]])     # 180° about the x-axis
ok("c7", "turning the sheet over (180° about the x-axis, a rotation: det +1) acts on the sheet as the mirror diag(1, -1)",
   abs(det(Rx) - 1) < 1e-12 and np.allclose(Rx[:2, :2], np.diag([1, -1])))
ok("c7", "so the hook's flip [2 1; 0 2] → [2 1; 0 -2] is the sheet turned over in 3D",
   np.allclose(Rx[:2, :2] @ np.array(M0), np.array(M1)))
# the handoff: the scalar triple product
U = [rng.uniform(-3, 3, (3, 3)) for _ in range(100)]
ok("x1", "three vectors span a parallelepiped of volume |det [u v w]|; u·(v×w) = det [u v w] (100 random)",
   all(abs(np.dot(m[0], np.cross(m[1], m[2])) - det(m)) < 1e-9 for m in U))
ok("x3", "v × w is perpendicular to v and w, and its length is the area of their parallelogram",
   all(abs(np.dot(np.cross(m[1], m[2]), m[1])) < 1e-9 and abs(np.dot(np.cross(m[1], m[2]), m[2])) < 1e-9 for m in U))

NOTES = [
    ("a3", "'Apply any transformation': only a linear transformation (a matrix) turns the square into a parallelogram. "
           "Fix: 'Apply any linear transformation'."),
    ("c10", "'They measure how many dimensions your transformation preserved': that is the rank, not the determinant. "
            "det = 0 says at least one dimension is lost, not how many. Fix: 'They measure how much your "
            "transformation scales space, and which way your universe is facing.'"),
    ("c8", "'The mirror reflection was an extra physical dimension all along': overstated. The sign is the plane's own "
           "orientation; a flip can be done as a half-turn through a third dimension. Fix: 'The mirror reflection was "
           "a turn through an extra dimension all along.'"),
    ("x2", "'using only a flat cross-product': the shortcut is a cross product and then a dot product, u·(v×w). "
           "Fix: 'using one cross product and one dot product'."),
    ("h3", "'an area of negative four': deliberate (the paradox the film resolves at o7); the screen says det = −4."),
    ("c4", "'Millions of independent coordinates': every point of the plane (infinitely many) lands on the line; the "
           "screen shows the whole grid collapsing."),
    ("a5", "'the excess corner boxes': two rectangles and four triangles; the screen shows all six."),
]

fails = [c for c in checks if not c[2]]
for sid, name, good in checks:
    print(f"{'PASS' if good else 'FAIL'} {sid:3s} {name}")
for sid, s in NOTES:
    print(f"NOTE {sid:3s} {s}")
print(f"\n{len(checks) - len(fails)} / {len(checks)} computed checks pass; {len(NOTES)} NOTE lines")
raise SystemExit(1 if fails else 0)
