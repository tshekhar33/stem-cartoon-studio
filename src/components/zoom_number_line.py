from manim import *
import numpy as np

NAVY='#16243A'; YELLOW='#F4C542'


class ZoomNumberLine(VGroup):
    """A number line drawn as the studio's physical road, with an exact decimal zoom.

    Positions are expressed as a *gap* below an anchor value (default 1), so values
    such as 1 - 10**-12 stay exact on screen: x = anchor_x - gap / s * unit, where
    s = 10**-k is the current window and ``self.k`` is a ValueTracker (k = log10 of
    the magnification). Tick marks are recomputed from k on every frame: ticks at
    spacing 10**-(m+1) for the three decades m around k, finer decades fading in as
    the zoom passes through them.
    """

    def __init__(self, y=0., x_left=-4., x_right=4., anchor_x=2., unit=4.6, anchor=1,
                 road_width=20, tick_width=3, tick_scale=1., **kwargs):
        super().__init__(**kwargs)
        self.y=y; self.x_left=x_left; self.x_right=x_right; self.anchor_x=anchor_x
        self.unit=unit; self.anchor=anchor
        self.tick_width=tick_width; self.tick_scale=tick_scale
        self.k=ValueTracker(0.)
        self.tick_opacity=ValueTracker(1.)
        self.road=Line(RIGHT*x_left+UP*y,RIGHT*x_right+UP*y,color=NAVY,stroke_width=road_width)
        self.centerline=self.road.copy().set_stroke(YELLOW,width=max(2,road_width/10),opacity=.8)
        self.ticks=always_redraw(self._make_ticks)
        self.add(self.ticks,self.road,self.centerline)

    # ---- mapping ----
    @property
    def s(self):
        return 10**(-self.k.get_value())

    def x_of_gap(self, gap):
        return self.anchor_x-gap/self.s*self.unit

    def point_of_gap(self, gap, dy=0.):
        return np.array([self.x_of_gap(gap),self.y+dy,0.])

    def visible(self, x, margin=.15):
        return self.x_left+margin<=x<=self.x_right-margin

    # ---- ticks ----
    def _make_ticks(self):
        k=self.k.get_value(); base=int(np.floor(k+1e-9)); frac=k-base
        g=VGroup(); master=self.tick_opacity.get_value()
        if master<.01: return g
        for m,op in ((base-1,1.),(base,1.),(base+1,frac)):
            if op<.02: continue
            step=10.**(-(m+1))
            spacing=step/self.s*self.unit
            if spacing<.03: continue
            h=(.1+.24*min(1.,spacing/self.unit))*self.tick_scale
            jmin=int(np.floor((self.anchor_x-self.x_right)/spacing))
            jmax=int(np.ceil((self.anchor_x-self.x_left)/spacing))
            for j in range(jmin,jmax+1):
                x=self.anchor_x-j*spacing
                if not self.visible(x,.05): continue
                top=self.y-self.road.get_stroke_width()/20*.12
                g.add(Line([x,top,0],[x,top-h,0],color=NAVY,stroke_width=self.tick_width,stroke_opacity=.75*op*master))
        return g

    # ---- dependents ----
    def tracked(self, mob, gap_fn, dy=0.):
        """Keep ``mob`` centred at the screen point of gap_fn() (opacity is the caller's)."""
        def upd(m):
            m.move_to([self.x_of_gap(gap_fn()),self.y+dy,0])
        mob.add_updater(upd); upd(mob)
        return mob
