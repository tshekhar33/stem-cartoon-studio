"""Why sin Turns Into cos: 'The speed of this shadow is the other shadow.' (Shorts v2 pilot, SHORTS_PLAYBOOK_V2.md)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py SinCosShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py SinCosShort

A point runs round a circle of radius R at one radian per second. Its shadow on the wall (height) is R sin t,
its shadow on the floor is R cos t. The velocity is the spoke turned a quarter turn, R(-sin t, cos t), so the
wall shadow's speed is R cos t: exactly the floor shadow, turned a quarter turn.
Look: midnight palette, Lexend type, every element inside the Shorts safe zone; Delta only at hook and payoff.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'src'))
from shorts_style import PALETTES, CX, HEAD_Y, SAFE_L, SAFE_R, fit_safe, make_T, delta_dark  # noqa: E402

config.frame_height=16; config.frame_width=9
PAL=PALETTES['midnight']
BG,INK,MUTE=PAL['bg'],PAL['ink'],PAL['mute']
SIN,COS,PT,VEL=PAL['b'],PAL['a'],PAL['c'],PAL['d']
T=make_T(PAL)
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
ONS=json.loads((HERE/'audio'/'word_onsets.json').read_text())
TOTAL=TL['duration']+.3

# vertical budget inside the safe zone (y 6.4 ... -4.0): headline 5.65 | circle 0.55-4.55 | floor 0.1 |
# middle band -0.1 ... -1.2 (sub-captions, chips, the payoff equation) | graph legend -1.5 | graph -1.85 ... -3.65
R=2.0; O=np.array([CX,2.55,0])
WALL_X=O[0]+R+.6; FLOOR_Y=O[1]-R-.45; BAND_Y=-.65
GX0,GX1=SAFE_L+.25,SAFE_R-.35; GS=(GX1-GX0)/TAU; GY=-2.75; GA=.9
HY=5.6


def cue(lid,word=None,nth=1):
    l=LINES[lid]
    if word is None: return l['start']
    i=-1
    for _ in range(nth): i=l['text'].index(word,i+1)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def on(lid,k): return ONS[lid][k]
def unit(v): return v/np.linalg.norm(v)
def swap(old,new):
    return Succession(FadeOut(old,shift=UP*.1,run_time=.14),FadeIn(new,shift=UP*.2,run_time=.22))   # small lift: never into the top strip
def head(*parts,y=HY):
    g=VGroup(*[T(s,size,c) for s,size,c in parts]).arrange(RIGHT,buff=.28,aligned_edge=DOWN)
    return fit_safe(g).move_to([CX,y,0])


class SinCosShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        th=ValueTracker(.35)
        clk=ValueTracker(0.)
        drv=Mobject(); drv.add_updater(lambda m,dt: clk.increment_value(dt)); self.add(drv)   # keeps waits live
        P=lambda: O+R*np.array([np.cos(th.get_value()),np.sin(th.get_value()),0])
        vel_op=ValueTracker(0.); wheel=ValueTracker(0.); graph_op=ValueTracker(1.)

        # ---------------- the live rig: circle, spoke, point, two shadows, the wall shadow's speed ----------------
        wall=Line([WALL_X,O[1]-R-.25,0],[WALL_X,O[1]+R+.25,0],color=MUTE,stroke_width=4)
        floor=Line([O[0]-R-.25,FLOOR_Y,0],[O[0]+R+.25,FLOOR_Y,0],color=MUTE,stroke_width=4)
        def rig():
            p=P(); c=np.cos(th.get_value()); w=1-wheel.get_value()
            g=VGroup(Circle(radius=R,color=INK,stroke_width=7,stroke_opacity=w).move_to(O),
                     Dot(O,radius=.07,color=INK,fill_opacity=w),
                     Line(O,p,color=INK,stroke_width=5,stroke_opacity=w))
            g.add(DashedLine(p,[WALL_X,p[1],0],color=SIN,stroke_width=3,dash_length=.12,stroke_opacity=.7),
                  DashedLine(p,[p[0],FLOOR_Y,0],color=COS,stroke_width=3,dash_length=.12,stroke_opacity=.7))
            g.add(Line([O[0],FLOOR_Y,0],[p[0],FLOOR_Y,0],color=COS,stroke_width=6,stroke_opacity=.55))
            g.add(Dot([WALL_X,p[1],0],radius=.13,color=SIN),Dot([p[0],FLOOR_Y,0],radius=.13,color=COS))
            # the wall shadow's speed (unit angular speed): R cos t, drawn in the floor shadow's colour
            L=R*c
            if abs(L)>.06:
                g.add(Arrow([WALL_X+.32,p[1],0],[WALL_X+.32,p[1]+L,0],buff=0,color=COS,stroke_width=8,max_tip_length_to_length_ratio=.3,max_stroke_width_to_length_ratio=12))
            g.add(Dot(p,radius=.15,color=PT))
            v=vel_op.get_value()
            if v>.01:
                vv=R*np.array([-np.sin(th.get_value()),np.cos(th.get_value()),0])
                g.add(Arrow(p,p+vv,buff=0,color=VEL,stroke_width=9,stroke_opacity=v,fill_opacity=v,max_tip_length_to_length_ratio=.16))
            return g
        rigm=always_redraw(rig)

        # ---------------- the graphs underneath: the height (sin) and its speed (cos), traced per lap ----------------
        def graphs():
            o=graph_op.get_value(); g=VGroup()
            if o<.01: return g
            g.add(Line([GX0,GY,0],[GX1,GY,0],color=MUTE,stroke_width=3,stroke_opacity=o))
            t1=th.get_value()%TAU
            if t1>.02:
                ts=np.linspace(0,t1,max(3,int(60*t1)))
                for f,col in ((np.sin,SIN),(np.cos,COS)):
                    pts=[[GX0+s*GS,GY+GA*f(s),0] for s in ts]
                    g.add(VMobject(stroke_color=col,stroke_width=7,stroke_opacity=o).set_points_smoothly(pts))
                g.add(Dot([GX0+t1*GS,GY+GA*np.sin(t1),0],radius=.09,color=SIN,fill_opacity=o),
                      Dot([GX0+t1*GS,GY+GA*np.cos(t1),0],radius=.09,color=COS,fill_opacity=o))
            return g
        gm=always_redraw(graphs)
        tags=VGroup(VGroup(Line(LEFT*.22,RIGHT*.22,color=SIN,stroke_width=7),T('height',36,SIN,NORMAL)).arrange(RIGHT,buff=.15),
                    VGroup(Line(LEFT*.22,RIGHT*.22,color=COS,stroke_width=7),T('its speed',36,COS,NORMAL)).arrange(RIGHT,buff=.15)).arrange(RIGHT,buff=.7)
        fit_safe(tags).move_to([CX,GY+GA+.42,0])
        wl=T('sin',40,SIN).move_to([WALL_X+.05,FLOOR_Y,0]); fl_l=T('cos',40,COS).next_to(floor,LEFT,buff=.18)

        # ---------------- frame 0: the claim, the object in motion, Delta pointing ----------------
        h0=head(('speed of',88,INK),('sin',100,SIN),('=',100,INK),('cos',100,COS))
        delta=delta_dark(PAL,1.0).move_to([SAFE_L+.68,1.45,0])
        self.add(wall,floor,wl,fl_l,gm,rigm,h0,tags,delta)
        self.hit('whoosh',0.); self.hit('stamp',0.)
        self.play(th.animate.set_value(1.9),delta.arm_to(np.array([O[0]-1.2,O[1]+.6,0])),run_time=1.6,rate_func=linear)
        self.play(FadeOut(delta,shift=DOWN*.2),th.animate.set_value(2.25),run_time=.4,rate_func=linear)
        # 'That's why the derivative of sine is cosine.'
        sub=fit_safe(T("that's the derivative",48,MUTE,NORMAL)).move_to([CX,BAND_Y,0])
        self.at(cue('l1','derivative')-.15)
        self.play(FadeIn(sub,shift=UP*.15),th.animate.set_value(3.0),run_time=.9,rate_func=linear); self.hit('pop')
        self.play(th.animate.set_value(3.55),run_time=max(.3,cue('b1')-.1-self.t),rate_func=linear)

        # ---------------- B-roll: the Ferris wheel (same circle, same point) ----------------
        def ferris():
            w=wheel.get_value()
            if w<.01: return VGroup()
            g=VGroup(Circle(radius=R,color=INK,stroke_width=8,stroke_opacity=w).move_to(O),
                     Circle(radius=R*.18,color=INK,stroke_width=5,stroke_opacity=w).move_to(O))
            t0=th.get_value()
            for k in range(8):
                a=t0+k*TAU/8; q=O+R*np.array([np.cos(a),np.sin(a),0])
                g.add(Line(O,q,color=MUTE,stroke_width=3,stroke_opacity=w))
                cab=RoundedRectangle(width=.42,height=.34,corner_radius=.08,stroke_width=0,fill_color=(PT if k==0 else MUTE),fill_opacity=w).move_to(q+DOWN*.24)
                g.add(Line(q,q+DOWN*.08,color=INK,stroke_width=3,stroke_opacity=w),cab)
            legs=VGroup(Line(O,O+np.array([-1.1,-R-.5,0]),color=MUTE,stroke_width=6,stroke_opacity=w),
                        Line(O,O+np.array([1.1,-R-.5,0]),color=MUTE,stroke_width=6,stroke_opacity=w))
            return VGroup(legs,g)
        fm=always_redraw(ferris)
        ride=head(('a Ferris wheel',92,INK))
        self.add(fm)
        self.at(on('b1',0)-.06)
        self.play(wheel.animate.set_value(1.),swap(VGroup(h0,sub),ride),th.animate.set_value(4.05),run_time=.6,rate_func=linear); self.hit('whoosh')
        hs=head(('height',96,INK),('=',100,INK),('sin',104,SIN))
        sin_tag=Circumscribe(wl,color=SIN,buff=.1)
        self.at(on('b1',2)-.06)
        self.play(swap(ride,hs),sin_tag,th.animate.set_value(4.7),run_time=.6,rate_func=linear); self.hit('stamp')
        self.play(th.animate.set_value(5.2),run_time=max(.3,cue('k1')-.1-self.t),rate_func=linear)

        # ---------------- build: the speed arrow is the spoke turned a quarter turn ----------------
        sp=head(('speed:',92,INK),('along the wheel',92,VEL))
        self.at(cue('k1')-.05)
        self.play(wheel.animate.set_value(0.),vel_op.animate.set_value(1.),swap(hs,sp),th.animate.set_value(5.75),run_time=.7,rate_func=linear); self.hit('swipe')
        self.remove(fm)
        self.play(th.animate.set_value(TAU+.55),run_time=max(.3,on('k1',2)-.06-self.t),rate_func=linear)
        def corner():
            p=P(); a=unit(O-p)*.32; b=unit(np.array([-np.sin(th.get_value()),np.cos(th.get_value()),0]))*.32
            return VMobject(stroke_color=SIN,stroke_width=6).set_points_as_corners([p+a,p+a+b,p+b])
        cm=always_redraw(corner)
        ra=head(('90°',104,SIN),('to the spoke',92,INK))
        self.play(Create(cm),swap(sp,ra),run_time=.4); self.hit('stamp')
        self.play(th.animate.set_value(TAU+.62),run_time=max(.3,cue('k2')-.1-self.t),rate_func=linear)
        # 'Turn the spoke a quarter turn, and you get the speed arrow.'
        p0=P(); spoke=Line(O,p0,color=INK,stroke_width=9)
        qt=head(('spoke',96,INK),('turned ¼',96,SIN),('=',100,INK),('speed',96,VEL))
        self.at(on('k2',0)-.06)
        self.add(spoke)
        self.play(Rotate(spoke,PI/2,about_point=O),swap(ra,qt),run_time=.9); self.hit('whoosh')
        self.at(on('k2',1)-.06)
        self.play(spoke.animate.shift(p0-O).set_color(VEL),run_time=.6); self.hit('stamp'); self.hit('ding',self.t+.05)
        self.play(FadeOut(spoke),run_time=.3)

        # ---------------- mid-roll rehook: at the very top, how fast? guess ----------------
        top=head(('at the top:',88,INK),('how fast?',100,SIN))
        self.at(cue('r1')-.05)
        self.play(swap(qt,top),th.animate.set_value(TAU+PI/2),run_time=1.4,rate_func=smooth); self.hit('swipe')
        chips=VGroup(*[VGroup(RoundedRectangle(width=2.0,height=.8,corner_radius=.25,stroke_color=c_,stroke_width=4,fill_color=BG,fill_opacity=1),
                               T(t_,44,c_)) for t_,c_ in (('fast',INK),('slow',INK),('zero',INK))]).arrange(RIGHT,buff=.25)
        for c_ in chips: c_[1].move_to(c_[0])
        fit_safe(chips).move_to([CX,BAND_Y,0])
        self.at(on('r1',3)-.25)
        self.play(LaggedStart(*[FadeIn(c_,scale=1.2) for c_ in chips],lag_ratio=.25),run_time=.6)
        for k in range(3): self.hit('pop',self.t-.5+.2*k)
        self.play(th.animate(rate_func=there_and_back).set_value(TAU+PI/2+.06),run_time=.8)
        # 'Zero. You're moving sideways, not up. And the floor shadow is at zero too.'
        zero=head(('speed at the top:',88,INK),('0',112,SIN))
        self.at(on('r2',0)-.06)
        self.play(chips[2][0].animate.set_stroke(SIN,7).set_fill(SIN,.18),chips[2][1].animate.set_color(SIN),
                  chips[0].animate.set_opacity(.3),chips[1].animate.set_opacity(.3),swap(top,zero),run_time=.45); self.hit('stamp')
        self.reveal_at=self.t
        self.at(on('r2',1)-.06)
        self.play(th.animate(rate_func=there_and_back).set_value(TAU+PI/2+.18),FadeOut(chips),run_time=1.2)
        z0=T('0',60,COS).move_to([O[0],FLOOR_Y-.5,0])
        self.at(on('r2',2)-.06)
        self.play(FadeIn(z0,scale=1.5),Flash([O[0],FLOOR_Y,0],color=COS,line_length=.25,flash_radius=.4),run_time=.5); self.hit('ding')

        # ---------------- proof: the arrow's upward part is the floor shadow, turned ----------------
        up=head(('up part',96,VEL),('=',100,INK),('floor part',96,COS))
        self.at(cue('p1')-.05)
        self.play(FadeOut(z0),swap(zero,up),th.animate.set_value(TAU+.85),run_time=.9,rate_func=smooth); self.hit('swipe')
        t1=TAU+.85; p1=O+R*np.array([np.cos(t1),np.sin(t1),0]); vv=R*np.array([-np.sin(t1),np.cos(t1),0])
        upc=Line(p1+np.array([vv[0],0,0]),p1+vv,color=VEL,stroke_width=10)            # the velocity's upward part
        hor=DashedLine(p1,p1+np.array([vv[0],0,0]),color=VEL,stroke_width=4,dash_length=.1)
        fl=Line([O[0],FLOOR_Y,0],[p1[0],FLOOR_Y,0],color=COS,stroke_width=12)        # the floor shadow, measured from the centre
        self.at(on('p1',1)-.06)
        self.play(Create(hor),Create(upc),run_time=.5); self.hit('click')
        self.at(on('p1',3)-.06)
        self.play(Create(fl),Flash(fl.get_end(),color=COS,line_length=.2,flash_radius=.35),run_time=.5); self.hit('pop')
        self.at(on('p1',5)-.1)
        flc=fl.copy()
        self.play(Rotate(flc,PI/2,about_point=flc.get_start()),run_time=.55); self.hit('whoosh')
        self.play(flc.animate.move_to(upc.get_center()),run_time=.5); self.hit('stamp'); self.hit('ding',self.t+.05)

        # ---------------- payoff: the speed of sine is cosine ----------------
        frac=VGroup(T('d',64,INK),Line(LEFT*.35,RIGHT*.35,color=INK,stroke_width=4),T('dx',58,INK)).arrange(DOWN,buff=.08)
        eq=VGroup(frac,T('sin x',80,SIN),T('=',80,INK),T('cos x',80,COS)).arrange(RIGHT,buff=.25)
        fit_safe(eq,w=6.2).move_to([CX,BAND_Y-.25,0])
        pay=head(('speed of',88,INK),('sin',100,SIN),('=',100,INK),('cos',100,COS))
        delta2=delta_dark(PAL,1.0).move_to([SAFE_L+.68,1.45,0])
        self.at(cue('p2')-.05)
        self.play(swap(up,pay),FadeIn(eq,shift=UP*.2),FadeOut(VGroup(hor,upc,fl,flc)),FadeOut(tags),FadeIn(delta2,shift=UP*.2),run_time=.6); self.hit('stamp'); self.hit('ding',self.t+.08)
        self.play(eq.animate(rate_func=there_and_back).scale(1.08),delta2.smile(),th.animate(rate_func=linear).set_value(TAU+1.6),run_time=1.0)
        self.at(on('p2',1)-.06)
        self.play(FadeOut(delta2,shift=DOWN*.2),th.animate.set_value(TAU+2.6),run_time=1.0,rate_func=linear)

        # ---------------- CTA and loop back to frame 0 ----------------
        self.at(cue('cta')-.05)
        self.play(FadeOut(VGroup(eq,cm)),FadeIn(tags),vel_op.animate.set_value(0.),th.animate.set_value(2*TAU-.2),run_time=.9,rate_func=smooth)
        h0b=head(('speed of',88,INK),('sin',100,SIN),('=',100,INK),('cos',100,COS))
        self.play(th.animate.set_value(2*TAU+.35),run_time=max(.2,TOTAL-.05-self.t),rate_func=linear)
        self.remove(pay); self.add(h0b)
        self.at(TOTAL)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def at(self,t):
        dt=t-self.t
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
