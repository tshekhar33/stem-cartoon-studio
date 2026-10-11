"""Viviani's theorem — 'Same total. Every single spot.'

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py VivianiShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py VivianiShort

Equilateral triangle, side s=6, height h=3*sqrt(3). For P inside, the perpendicular distances
to the three sides satisfy d1+d2+d3 = h (areas: s*d1/2 + s*d2/2 + s*d3/2 = s*h/2).
Every segment, foot and readout is computed from P each frame; readouts are scaled so h = 10.
Outside the triangle the plain (unsigned) sum exceeds h, shown as the honest limit.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'src'))
from characters.delta import DeltaCharacter

config.frame_height=16; config.frame_width=9
BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'; GOLD='#D9A21B'
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
TOTAL=TL['duration']
SANS='Inter'


def cue(lid,word=None,nth=1):
    l=LINES[lid]
    if word is None: return l['start']
    i=-1
    for _ in range(nth): i=l['text'].index(word,i+1)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def spring(t): return 1-np.exp(-6.5*t)*np.cos(10.5*t) if t<1 else 1.
def tex(s,size=72,color=INK): return MathTex(s,font_size=size,color=color)
def words(s,size=100,color=INK): return Text(s,font=SANS,font_size=size,color=color,weight=HEAVY)
def fit(m,w=8.2):
    if m.width>w: m.scale_to_fit_width(w)
    return m
def unit(v): return v/np.linalg.norm(v)


S=6.0; H=S*np.sqrt(3)/2
BASE_Y=-1.55
V=[np.array([-S/2,BASE_Y,0]),np.array([S/2,BASE_Y,0]),np.array([0,BASE_Y+H,0])]
# side i is opposite... use explicit sides: base (V0V1), right (V1V2), left (V2V0)
SIDES=[(V[0],V[1]),(V[1],V[2]),(V[2],V[0])]
COLS=[TEAL,CORAL,GOLD]
CEN=sum(V)/3
SCALE=10/H   # readouts in units where the height is 10


def foot(P,a,b):
    d=unit(b-a); return a+np.dot(P-a,d)*d


def dist(P,a,b): return np.linalg.norm(P-foot(P,a,b))


def inside(P):
    for a,b in SIDES:
        n=np.array([-(b-a)[1],(b-a)[0],0])
        if np.dot(P-a,n)<-1e-9: return False
    return True


def path(u):
    a=2*np.pi*u
    return CEN+np.array([1.2*np.sin(a),1.0*np.sin(2*a+.5),0])


class VivianiShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        HY=5.6
        floor=Line([-4.6,-3.85,0],[-3.25,-3.85,0],color=INK,stroke_width=22)
        delta=DeltaCharacter().scale(.95); delta.move_to([-3.95,0,0]); delta.shift(UP*(-3.85+.12-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        def blink(m):
            t=self.renderer.time%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        delta.eyes.add_updater(blink)
        contours=VGroup(*[Polygon(*[CEN+(v-CEN)*k for v in V],stroke_color=TEAL,stroke_width=2,stroke_opacity=.08,fill_opacity=0) for k in (1.18,1.36)])
        tri=Polygon(*V,stroke_color=INK,stroke_width=12,fill_color='#FFFDF6',fill_opacity=1)

        px=ValueTracker(path(0)[0]); py=ValueTracker(path(0)[1])
        P=lambda: np.array([px.get_value(),py.get_value(),0])
        def perps():
            g=VGroup()
            for (a,b),c in zip(SIDES,COLS):
                F=foot(P(),a,b); g.add(Line(P(),F,color=c,stroke_width=11))
                if np.linalg.norm(P()-F)>.35:
                    d=unit(b-a); n=unit(P()-F)
                    g.add(VMobject(stroke_color=INK,stroke_width=3).set_points_as_corners([F+d*.17,F+d*.17+n*.17,F+n*.17]))
            return g
        pg=always_redraw(perps)
        pdot=always_redraw(lambda: Dot(P(),radius=.17,color=INK).set_stroke(WHITE,3))

        # stacked bar: the three distances laid end to end against the height
        BX0=-H/2; BY=-2.95
        ref=DashedVMobject(Rectangle(width=H,height=.42,stroke_color=INK,stroke_width=4).move_to([0,BY,0]),num_dashes=40)
        endcap=Line([H/2,BY-.42,0],[H/2,BY+.42,0],color=INK,stroke_width=7)
        def bar():
            g=VGroup(); x=BX0
            for (a,b),c in zip(SIDES,COLS):
                d=dist(P(),a,b)
                if d>1e-3: g.add(Rectangle(width=d,height=.42,stroke_width=0,fill_color=c,fill_opacity=1).move_to([x+d/2,BY,0]))
                x+=d
            return g
        bg=always_redraw(bar)
        def total():
            t=sum(dist(P(),a,b) for a,b in SIDES)*SCALE
            ok=abs(t-10)<.05
            return VGroup(tex(r'd_1+d_2+d_3=',66),tex(f'{t:.1f}',80,INK if ok else CORAL)).arrange(RIGHT,buff=.15).move_to([0,-4.2,0])
        tot=always_redraw(total)
        hlab=words('height',40,INK).next_to(endcap,UP,buff=.12).shift(LEFT*.55)

        h0=fit(words('Same total.',110)).move_to([0,HY,0])
        self.add(contours,floor,delta,tri,pg,pdot,ref,bg,endcap,hlab,tot,h0)

        # ---------------- HOOK: point already moving on frame 0 ----------------
        u=ValueTracker(0.)
        def follow(m): px.set_value(path(u.get_value())[0]); py.set_value(path(u.get_value())[1])
        drv=Mobject(); drv.add_updater(follow); self.add(drv)
        self.hit('stamp',0.); self.hit('whoosh',0.)
        h1=fit(words('Every single spot.',96,TEAL)).move_to([0,HY,0])
        self.play(u.animate.set_value(.25),run_time=cue('h1','Every')-.1,rate_func=linear)
        self.play(u.animate.set_value(.32),Succession(FadeOut(h0,run_time=.1),FadeIn(h1,scale=1.3,run_time=.2)),run_time=.3,rate_func=linear)
        self.hit('stamp')
        self.play(u.animate.set_value(.6),run_time=max(.3,cue('h2')-self.t),rate_func=linear)
        h2=fit(VGroup(words('3 distances',90),words('= always 10',90,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.play(Succession(FadeOut(h1,shift=UP*.3,run_time=.14),FadeIn(h2,shift=UP*.3,run_time=.22)),u.animate.set_value(.75),run_time=.4); self.hit('swipe')
        self.play(u.animate.set_value(1.6),run_time=max(.5,cue('h2','same length')-self.t),rate_func=smooth)
        self.play(Circumscribe(tot,color=TEAL,buff=.12),Flash(endcap.get_top(),color=TEAL,line_length=.25,flash_radius=.35),run_time=.5); self.hit('ding')
        drv.clear_updaters(); self.remove(drv)

        # ---------------- LOCK-IN: pull toward a side ----------------
        self.at(cue('l1'))
        self.hit('whoosh')
        self.play(px.animate.set_value(-.4),py.animate.set_value(BASE_Y+.22),run_time=1.0,rate_func=smooth)
        self.play(px.animate.set_value(.15),py.animate.set_value(BASE_Y+H-.6),run_time=1.1,rate_func=smooth); self.hit('click')
        self.at(cue('l1','I didn')-.1)
        self.play(delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),run_time=.25)
        self.play(delta.arm_rest(),px.animate.set_value(-.45),py.animate.set_value(-.05),run_time=.6)
        h3=fit(VGroup(words('one cut',100),words('explains it',90,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('l1','One cut')-.1)
        self.play(Succession(FadeOut(h2,shift=UP*.3,run_time=.14),FadeIn(h3,shift=UP*.3,run_time=.22)),run_time=.35); self.hit('swipe')

        # ---------------- BODY 1: three triangles ----------------
        Pf=P()
        spokes=VGroup(*[DashedLine(Pf,v,color=INK,stroke_width=6,dash_length=.14) for v in V])
        self.at(cue('b1a','corners')-.25)
        self.play(LaggedStart(*[Create(s_) for s_ in spokes],lag_ratio=.2),run_time=.6); self.hit('click')
        pieces=VGroup(*[Polygon(Pf,a,b,stroke_width=0,fill_color=c,fill_opacity=.22) for (a,b),c in zip(SIDES,COLS)])
        self.at(cue('b1b','three smaller')-.1)
        self.play(LaggedStart(*[FadeIn(p_) for p_ in pieces],lag_ratio=.25),run_time=.6); self.hit('pop')
        self.bring_to_front(spokes,pg,pdot)
        edges=VGroup(*[Line(a,b,color=c,stroke_width=16) for (a,b),c in zip(SIDES,COLS)])
        self.at(cue('b1b','full side')-.1)
        self.play(LaggedStart(*[Create(e) for e in edges],lag_ratio=.2),run_time=.6); self.hit('swipe')
        self.at(cue('b1b','its height')-.1)
        pulse=perps().set_stroke(width=20)
        self.play(FadeIn(pulse),run_time=.25); self.hit('click')
        self.play(FadeOut(pulse),run_time=.35)

        # ---------------- REHOOK + BODY 2: areas ----------------
        h4=fit(VGroup(words('add the',96),words('areas',110,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('r1'))
        self.play(Succession(FadeOut(h3,shift=UP*.3,run_time=.14),FadeIn(h4,scale=1.3,run_time=.22)),FadeOut(VGroup(ref,bg,endcap,hlab,tot)),run_time=.35); self.hit('stamp')
        self.play(*[p_.animate.shift(unit((SIDES[i][0]+SIDES[i][1])/2-Pf)*.35) for i,p_ in enumerate(pieces)],rate_func=there_and_back,run_time=.7)
        Y1=-2.75; Y2=-3.85
        row1=VGroup(tex(r'\tfrac12 s\,d_1',76,TEAL),tex('+',76),tex(r'\tfrac12 s\,d_2',76,CORAL),tex('+',76),tex(r'\tfrac12 s\,d_3',76,GOLD)).arrange(RIGHT,buff=.15)
        fit(row1,7.6).move_to([.35,Y1,0])
        self.at(cue('b2a','half')-.1)
        self.play(LaggedStart(*[FadeIn(m,shift=UP*.2) for m in row1],lag_ratio=.18),run_time=.8); self.hit('click')
        row2=VGroup(tex('=',80),tex(r'\tfrac12 s\,h',80,INK)).arrange(RIGHT,buff=.2).move_to([.35,Y2,0])
        self.at(cue('b2b','whole')-.1)
        self.play(pieces.animate.set_fill(opacity=.55),rate_func=there_and_back,run_time=.8); self.hit('swipe')
        self.at(cue('b2b','Half')-.1)
        self.play(FadeIn(row2,shift=UP*.2),tri.animate.set_stroke(TEAL),run_time=.4); self.hit('pop')
        self.play(tri.animate.set_stroke(INK),run_time=.3)
        # cancel ½s
        def stick(a_,b_):
            m=(a_+b_)/2; d=unit(b_-a_); n=np.array([-d[1],d[0],0]); return Line(m-n*.25,m+n*.25,color=INK,stroke_width=8)
        sticks=VGroup(*[stick(a_,b_) for a_,b_ in SIDES])
        self.at(cue('b2c','Same side')-.05)
        self.play(LaggedStart(*[FadeIn(t_,scale=2) for t_ in sticks],lag_ratio=.25),run_time=.6); self.hit('click')
        self.at(cue('b2c','cancels')-.25)
        cancel=VGroup(*[Line(m.get_corner(DL)+RIGHT*.02,m.get_corner(DL)+RIGHT*(.62)+UP*m.height,color=CORAL,stroke_width=7) for m in (row1[0],row1[2],row1[4],row2[1])])
        self.play(LaggedStart(*[Create(c_) for c_ in cancel],lag_ratio=.15),run_time=.6); self.hit('click')
        final=VGroup(tex('d_1',96,TEAL),tex('+',96),tex('d_2',96,CORAL),tex('+',96),tex('d_3',96,GOLD),tex('=',96),tex('h',104,INK)).arrange(RIGHT,buff=.18)
        h5=fit(final).move_to([0,HY,0])
        self.at(cue('b2c','must add')-.1)
        self.play(Succession(FadeOut(h4,shift=UP*.3,run_time=.14),FadeIn(h5,scale=1.3,run_time=.22)),run_time=.4); self.hit('stamp')
        self.riser(.8)
        self.play(FadeOut(VGroup(row1,row2,cancel,spokes,pieces,edges,sticks)),run_time=.5)
        self.add(ref,bg,endcap,hlab,tot); self.bring_to_front(pg,pdot)
        self.play(FadeIn(VGroup(ref,endcap,hlab)),run_time=.3); self.hit('ding')

        # ---------------- REHOOK 2 + honest limit ----------------
        h6=fit(VGroup(words('the',90),words('catch?',110,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('r2'))
        self.play(Succession(FadeOut(h5,shift=UP*.3,run_time=.14),FadeIn(h6,scale=1.3,run_time=.22)),delta.surprised(),run_time=.35); self.hit('swipe')
        self.at(cue('b3','outside')-.2)
        self.hit('whoosh')
        self.play(px.animate.set_value(2.55),py.animate.set_value(1.55),run_time=.9,rate_func=smooth)
        self.hit('stamp')
        h7=fit(VGroup(words('outside:',90),words('overshoots',96,CORAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.play(Succession(FadeOut(h6,shift=UP*.3,run_time=.14),FadeIn(h7,shift=UP*.3,run_time=.22)),run_time=.35)
        self.at(cue('b3','only works')-.1)
        self.play(px.animate.set_value(path(0)[0]+.3),py.animate.set_value(path(0)[1]),delta.smile(),run_time=.8,rate_func=smooth); self.hit('ding')

        # ---------------- CTA → loop back to frame 0 ----------------
        self.at(cue('cta'))
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),run_time=.2)
        self.play(delta.arm_rest(),run_time=.2)
        h0e=h0.copy()
        self.hit('whoosh')
        self.play(px.animate.set_value(path(0)[0]),py.animate.set_value(path(0)[1]),
                  Succession(FadeOut(h7,run_time=.2),FadeIn(h0e,run_time=.3)),run_time=max(.5,TOTAL-self.t-.02),rate_func=smooth)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def riser(self,d): self.sfx.append((self.t,f'riser:{d}'))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
