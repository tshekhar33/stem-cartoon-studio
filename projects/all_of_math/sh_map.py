"""MAP (0:33-0:58, "the map of math in 30 seconds"). The map stays big; each region lights on its name and its one
question appears beside it (how far? what can whole numbers do? what happens when you repeat a move? what can roll?
what if you never stop adding? how likely?). At "nothing in common" the questions shiver apart; at "how far" the
geometry question glows and Pip turns to it, and the chapter break takes the map over (atlas.overlay)."""
import math

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, RCOL, REGIONS, BIG, POSES

T0 = C.end("h7") + 0.05
T_Q = C("question")
CUE = [C("geo"), C("num"), C("alg"), C("shp"), C("cal"), C("pro")]
T_NOTH, T_FAR = C("nothing"), C("howfar")
I0 = A.interlude(0)[0]
T_END = I0 + 1.4
QS = ["How far?", "What can whole numbers do?", "What happens when you repeat a move?", "What can roll?",
      "What if you never stop adding?", "How likely?"]

pip = A.host(250.0, 205.0, 1000.0, 1.0, seed=4.4)
pip.key(-1.0, POSES["point"])
for k, tk in enumerate(CUE):
    pip.key(tk - 0.2, POSES["point"] if k in (0, 1, 2, 5) else POSES["point_up"] if k == 4 else POSES["point"], hold=0.8)
pip.key(T_NOTH - 0.2, POSES["shrug"], hold=1.0)
pip.key(T_FAR - 0.3, POSES["point"], hold=1.5)
for k, tk in enumerate(CUE):
    pip.look_w(tk - 0.3, (CUE[k + 1] - 0.3) if k < 5 else T_NOTH, A.region_centre(*BIG, 0.0, k, 0.6))
pip.look_w(T_NOTH, T_END, A.region_centre(*BIG, 0.0, 0, 0.6))
pip.expr(-1.0, "happy")
pip.expr(T_NOTH, "think")
pip.expr(T_FAR, "determined")
pip.mark(T_FAR + 0.1, "spark", 1.0)
pip.bake(t_end=T_END + 1.0)


def label_pos(k):
    x, y = A.region_centre(*BIG, 0.0, k, 1.18)
    right = x > BIG[0] + 1
    return x + (30 if right else -30), y, ("l" if right else "r")


def draw_MAP(ctx, t):
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.5)
    lit = {k: 0.9 * appear(t, CUE[k] - 0.1, 0.4) * (1 - 0.6 * appear(t, CUE[k] + 1.6, 0.6)) for k in range(6)}
    if t > T_FAR - 0.2:
        lit = {k: v * (1 - appear(t, T_FAR - 0.2, 0.5)) for k, v in lit.items()}
    visited = {k: 0.6 * appear(t, CUE[k] + 1.0, 0.8) for k in range(6)}
    if t < I0 + 0.1:                      # the chapter break draws the same map from I0
        A.draw_map(ctx, *BIG, A.map_rot(t), t, a, lit=lit, visited=visited, dim_rest=0.5 * vis(t, T_Q - 0.3, CUE[0], 0.3, 0.3))
    la = a * (1 - appear(t, I0 - 0.1, 0.5))
    for k in range(6):
        if t < CUE[k] - 0.1:
            continue
        x, y, al = label_pos(k)
        sh = 0.0
        if T_NOTH - 0.1 < t < T_FAR:
            sh = 6.0 * math.sin(31 * t + k) * vis(t, T_NOTH - 0.1, T_FAR - 0.6, 0.2, 0.4)
        hot = 1.0 if k == 0 and t > T_FAR - 0.2 else 0.0
        fade = 1.0 - 0.55 * appear(t, T_FAR - 0.2, 0.5) * (1 - hot)
        sc, pa = kit.pop(t, CUE[k] - 0.1)
        A.text(ctx, REGIONS[k][0], x + sh, y - 26, 40 * sc, RCOL[k], la * pa * fade, al, "disp_sb", glow=0.5 * hot)
        A.text(ctx, QS[k], x + sh, y + 22, 36 * sc, WHITE, la * pa * fade, al, "disp_m", glow=0.6 * hot)
    A.draw_pip(ctx, pip, t, a)
