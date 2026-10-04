"""Cover variants for Test & Compare (1280x720). COVER=A|B|C  (A: object + contradiction, B: same object reframed, C: no text).
Render:  COVER=A python -m mograph.render --film projects/derivative_x3_cube/cover.py --scale 0.6667 --stills 0 --still-dir out/covers_A"""
import os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film import *          # noqa: F401,F403
from film import Film as MainFilm, C, S, E
from film_base import *
from mograph.camera import Camera

VAR = os.environ.get("COVER", "A")
T_REF = {"A": C("not6") + 1.4, "B": S("d2") + 2.5, "C": C("not6") + 1.4}[VAR]   # cue-relative, survives re-timing


class Film(MainFilm):
    fps = 30

    def __init__(self, scale=1.0):
        super().__init__(scale)
        self.duration = 1.0 / 30

    def blur_samples(self, t): return [(0.0, 1.0)]
    def post_params(self, t): return dict(grain=0.012, chroma=0.8)

    def camera(self, t):
        if VAR == "A":
            return Camera(target=(1.0, 1.0, 1.0), az=36, el=24, dist=7.4, focal=FOCAL, center=(1130, 560))
        if VAR == "B":
            return Camera(target=(1.3, 1.1, 1.3), az=30, el=14, dist=10.0, focal=FOCAL, center=(960, 560))
        return Camera(target=(1.0, 1.0, 1.0), az=40, el=26, dist=6.4, focal=FOCAL, center=(960, 560))

    def draw(self, ctx, t):
        tr = T_REF
        cam = self.camera(tr)
        self.draw_bg(ctx, cam, tr)
        self.draw_floor(ctx, cam, tr, 1.0)
        sol = self.solids(tr)
        self.draw_shadow(ctx, cam, [sol["cube"], sol["slab.x"], sol["slab.y"], sol["slab.z"]], tr, 1.0)
        self.draw_world(ctx, cam, tr, sol)
        if VAR == "A":
            draw_text(ctx, "3", 96, 560, "disp_xb", 470, ACC, alpha=1.0, glow=0.9, rid=None)
            draw_text(ctx, "NOT", 118, 700, "disp_xb", 150, BONE, alpha=1.0, rid=None)
            draw_text(ctx, "6", 520, 700, "disp_xb", 150, BONE, alpha=0.85, rid=None)
            sp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=22, StrokeCap=skia.Paint.kRound_Cap, Color=sk(ACC))
            pth = skia.Path(); pth.moveTo(500, 716); pth.lineTo(606, 584); ctx.c.drawPath(pth, sp)
