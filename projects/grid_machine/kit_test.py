from manim import *
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gridkit import *  # noqa
config.frame_height = 16; config.frame_width = 9


class GridTest(Scene):
    def construct(self):
        self.always_update_mobjects = True
        self.add(paper())
        T = lambda: self.renderer.time
        M = [[2, 1], [1, .5]]
        mach = Machine()
        lev = lambda t: smooth(min(1, max(0, (t + .2) / .6)))
        u = lambda: smooth(min(1, max(0, (T() - .25) / 1.5)))
        pip = Pip(T, x=-3.0, floor=-3.9, scale=1.2, yaw=35.)
        pip.arm(-1, 'L', 'hold', 0, at=tuple(mach.knob(lev(-1))[:2]))
        for k in range(1, 9):
            tk = -.2 + .1 * k; pip.arm(tk, 'L', 'hold', .1, at=tuple(mach.knob(lev(tk))[:2]))
        pip.lean.set(-1, 9., 0); pip.lean.set(.6, 3., .5); pip.expression(-1, 'sly'); pip.expression(1.4, 'surprised'); pip.look(-1, (.5, 2.0), 0)
        self.add(always_redraw(lambda: sheet(lerp_m(M, u()), (.4, 1.4), 1.1)),
                 always_redraw(lambda: unit_area(lerp_m(M, u()), (.4, 1.4), 1.1)),
                 always_redraw(lambda: basis(lerp_m(M, u()), (.4, 1.4), 1.1)),
                 always_redraw(lambda: mach.mob(M, lev(T()), u())), pip.mob())
        self.wait(2.4)
