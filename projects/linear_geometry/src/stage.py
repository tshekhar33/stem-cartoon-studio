"""The film's standing set: the command arrows, their labels, the printer head and the commands
panel, built from one state so that the last frame of a chapter and the first of the next match."""
from manim import *
import numpy as np

from theme import *
from components import (O, U, V, V2, W3, P, vec, vec_label, head, cmd_row, cmd_title, base_line,
                        v_turn, ANG_V, LEN_V, LEN_V2)


def u_arrow():
    return vec(U, TEAL, z=6)


def u_label():
    return vec_label("u", O, U, TEAL, side=-1)


def v_arrow(v=V2):
    return vec(v, AMBER, z=5)


def v_label(v=V2, name="v"):
    """Above the amber part while v lies along u, upper left of it once tilted."""
    v = np.asarray(v, dtype=float)
    flat = abs(v[1]) < 1e-6
    return vec_label(name, O, v, AMBER, side=1, frac=0.75 if flat else 0.55)


def v_label_turn(lam):
    """The label while v turns between tilted (lam 0) and flat (lam 1)."""
    v = v_turn(lam)
    return vec_label("v", O, v, AMBER, side=1, frac=0.55 + 0.2 * lam)


def w_arrow():
    return vec(W3, RED, z=5)


def w_label():
    return vec_label("w", O, W3, RED, side=-1, frac=0.62)


def panel(v=V2, rows=("u", "v"), v_name="v"):
    """Commands panel: title and one row per command (the icon shows the command's direction)."""
    g = VGroup(cmd_title())
    g.rows = {}
    for r in rows:
        vv = {"u": U, "v": v, "w": W3}[r]
        col = {"u": TEAL, "v": AMBER, "w": RED}[r]
        row = cmd_row(r, vv, col, label=v_name if (r == "v" and len(v_name) > 1) else None)
        g.rows[r] = row
        g.add(row)
    return g


class Standing:
    """The standing set for one state: arrows u and v (and w), labels, head, panel, the line."""

    def __init__(self, v=V2, head_at=O, rows=("u", "v"), line=True, w=False, v_name="v"):
        self.vv, self.v_name = v, v_name
        self.u, self.ul = u_arrow(), u_label()
        self.v, self.vl = v_arrow(v), v_label(v, v_name)
        self.h = head(head_at)
        self.panel = panel(v, rows, v_name)
        self.line = base_line() if line else None
        self.w = w_arrow() if w else None
        self.wl = w_label() if w else None

    def mobs(self):
        return [m for m in (self.line, self.v, self.u, self.vl, self.ul, self.w, self.wl, self.h, self.panel)
                if m is not None]

    def keep(self):
        return self.mobs()

    def refresh(self, v=None, head_at=O):
        """New static arrows, labels and head for a new v (the line and the panel stay).
        Returns (new, old) lists for a snap."""
        old = [self.u, self.ul, self.v, self.vl, self.h]
        self.vv = self.vv if v is None else v
        self.u, self.ul = u_arrow(), u_label()
        self.v, self.vl = v_arrow(self.vv), v_label(self.vv, self.v_name)
        self.h = head(head_at)
        return [self.u, self.ul, self.v, self.vl, self.h], old
