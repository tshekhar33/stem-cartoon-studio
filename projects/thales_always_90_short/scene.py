"""Thales' theorem — vertical Short in the studio's warm cartoon style.

Proof render:  manim -r 540,960  --fps 30 scene.py ThalesShort
Master render: manim -r 1080,1920 --fps 30 scene.py ThalesShort

All geometry is computed from one tracker, theta = angle POB (degrees):
P = O + r(cos theta, sin theta); alpha = theta/2 (at A and at P), beta = 90 - theta/2.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'src'))
from characters.delta import DeltaCharacter

config.frame_height=16
config.frame_width=9

BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
TOTAL=TL['duration']+.35


def cue(lid,word=None,after=False,nth=1):
    l=LINES[lid]
    if word is None:
        return l['start']
    i=-1
    for _ in range(nth):
        i=l['text'].index(word,i+1)
    if after:
        i+=len(word)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


HL_Y=5.6
O=np.array([0.,.5,0.]); R=3.2
A=O+LEFT*R; B=O+RIGHT*R
FLOOR_Y=-2.75


def tex(s,size=72,color=INK):
    return MathTex(s,font_size=size,color=color)


class ThalesShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        th=ValueTracker(130.)
        P=lambda: O+R*np.array([np.cos(np.radians(th.get_value())),np.sin(np.radians(th.get_value())),0])

        # subject-derived ambient: faint concentric circles of the same centre
        rings=VGroup(*[Circle(radius=R+d,color=TEAL,stroke_width=2,stroke_opacity=.08).move_to(O) for d in (-1.4,-.7,.7,1.4)])
        circle=Circle(radius=R,color=INK,stroke_width=10).move_to(O)
        diam=Line(A,B,color=INK,stroke_width=10)
        dots=VGroup(Dot(A,radius=.13,color=INK),Dot(B,radius=.13,color=INK),Dot(O,radius=.1,color=INK))
        labA=tex('A',62).next_to(A,LEFT,buff=.18); labB=tex('B',62).next_to(B,RIGHT,buff=.18)
        floor=Line([-4.6,FLOOR_Y,0],[-2.4,FLOOR_Y,0],color=INK,stroke_width=26)
        delta=DeltaCharacter().scale(1.25)
        delta.move_to([-3.55,0,0]); delta.shift(UP*(FLOOR_Y+.14-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        def blink(m):
            t=self.renderer.time%3.3
            for e,h in zip(m,eyes_h):
                e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        delta.eyes.add_updater(blink)

        pt=always_redraw(lambda: Dot(P(),radius=.17,color=CORAL))
        legs=always_redraw(lambda: VGroup(Line(P(),A,color=CORAL,stroke_width=9),Line(P(),B,color=CORAL,stroke_width=9)))
        corner=always_redraw(lambda: RightAngle(Line(P(),A),Line(P(),B),length=.42,color=YELLOW,stroke_width=8,quadrant=(1,1)))
        deg=always_redraw(lambda: tex(r'90^\circ',64).move_to(np.clip(P()+(P()-O)/R*.95,[-3.7,-9,0],[3.7,4.6,0])))

        # headline: the claim
        hl=VGroup(tex(r'\angle P',124,CORAL),tex('=',124),tex(r'90^\circ',124,TEAL)).arrange(RIGHT,buff=.35).move_to([0,HL_Y,0])

        self.add(rings,circle,diam,dots,labA,labB,floor,delta,legs,corner,pt,deg,hl)

        # ---------------- HOOK: the point races, the corner never changes ----------------
        self.sfx.append((0.,'stamp'))
        t1=cue('h1','The angle')
        self.play(th.animate.set_value(30.),run_time=.85,rate_func=smooth); self.sfx.append((self.t,'tick'))
        self.play(th.animate.set_value(160.),run_time=.85,rate_func=smooth); self.sfx.append((self.t,'tick'))
        self.play(th.animate.set_value(75.),run_time=max(.3,t1-self.t),rate_func=smooth); self.sfx.append((self.t,'tick'))
        self.at(cue('h1','ninety')-.1)
        self.sfx.append((self.t,'stamp'))
        self.play(Indicate(hl[2],color=TEAL,scale_factor=1.15),Flash(P(),color=YELLOW,line_length=.3,flash_radius=.6),run_time=.6)
        # Not roughly. Exactly. Every single time.
        approx=tex(r'\approx',124).move_to(hl[1])
        self.at(cue('h2','roughly')-.1)
        self.play(Succession(FadeOut(hl[1],run_time=.08),FadeIn(approx,run_time=.1)))
        strike=Line(approx.get_corner(DL)+DL*.12,approx.get_corner(UR)+UR*.12,color=INK,stroke_width=10)
        self.play(Create(strike),run_time=.22); self.sfx.append((self.t,'pop'))
        self.at(cue('h2','Exactly')-.08)
        self.play(Succession(FadeOut(VGroup(approx,strike),run_time=.1),FadeIn(hl[1],scale=1.8,run_time=.18)))
        self.sfx.append((self.t,'stamp'))
        self.at(cue('h2','Every'))
        for v in (20.,150.,110.):
            self.play(th.animate.set_value(v),run_time=.45,rate_func=smooth); self.sfx.append((self.t,'tick'))

        # ---------------- LOCK-IN ----------------
        bubble=self.thought_bubble(delta)
        why=tex(r'\text{why?}',80,CORAL).move_to(bubble[0])
        self.at(cue('l1'))
        self.play(FadeIn(bubble,scale=.6),run_time=.35)
        self.play(FadeIn(why,scale=1.4),run_time=.25); self.sfx.append((self.t,'pop'))
        self.at(cue('l1','I only'))
        self.play(delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),run_time=.3)
        self.play(delta.arm_rest(),run_time=.3)
        self.at(cue('l1','one extra')-.1)
        self.play(Indicate(dots[2],color=TEAL,scale_factor=2.2),run_time=.6)
        self.at(cue('l2'))
        self.play(FadeOut(VGroup(bubble,why),scale=.8),run_time=.3)

        # ---------------- BODY 1: the radius ----------------
        th.set_value(110.)
        radius=always_redraw(lambda: Line(O,P(),color=TEAL,stroke_width=9))
        self.at(cue('b1a','center')-.1)
        self.play(Create(radius),run_time=.6); self.sfx.append((self.t,'pop'))
        self.add(pt)
        # equal radii: tick marks on OA, OB, OP
        def ticks():
            g=VGroup()
            for X in (A,B,P()):
                mid=(O+X)/2; d=(X-O)/np.linalg.norm(X-O); n=np.array([-d[1],d[0],0])
                g.add(Line(mid-n*.2,mid+n*.2,color=INK,stroke_width=7))
            return g
        tk=always_redraw(ticks)
        self.at(cue('b1b','same length')-.1)
        self.play(FadeIn(tk),run_time=.4); self.sfx.append((self.t,'tick'))
        fills=always_redraw(lambda: VGroup(
            Polygon(A,O,P(),stroke_width=0,fill_color=TEAL,fill_opacity=.18),
            Polygon(O,B,P(),stroke_width=0,fill_color=CORAL,fill_opacity=.16)))
        self.at(cue('b1b','two isosceles')-.1)
        self.play(FadeIn(fills),run_time=.5)
        self.bring_to_front(legs,radius,corner,pt,deg)

        # alpha at A and at P (triangle AOP), beta at B and at P (triangle BOP)
        def arc(V,X,Y,color,rad=.62):
            return Angle(Line(V,X),Line(V,Y),radius=rad,color=color,stroke_width=8,other_angle=False)
        def safe_arc(V,X,Y,color,rad=.62):
            a=Angle(Line(V,X),Line(V,Y),radius=rad,color=color,stroke_width=8)
            if a.get_value()>PI: a=Angle(Line(V,X),Line(V,Y),radius=rad,color=color,stroke_width=8,other_angle=True)
            return a
        aA=always_redraw(lambda: safe_arc(A,B,P(),TEAL,.75))
        aPa=always_redraw(lambda: safe_arc(P(),A,O,TEAL,.62))
        bB=always_redraw(lambda: safe_arc(B,P(),A,CORAL,.75))
        bPb=always_redraw(lambda: safe_arc(P(),O,B,CORAL,.9))
        def glabel(V,X,Y,s,color,rad):
            u=(X-V)/np.linalg.norm(X-V)+(Y-V)/np.linalg.norm(Y-V); u=u/np.linalg.norm(u)
            return tex(s,58,color).move_to(V+u*rad)
        lA=always_redraw(lambda: glabel(A,B,P(),r'\alpha',TEAL,1.2))
        lPa=always_redraw(lambda: glabel(P(),A,O,r'\alpha',TEAL,1.05))
        lB=always_redraw(lambda: glabel(B,P(),A,r'\beta',CORAL,1.2))
        lPb=always_redraw(lambda: glabel(P(),O,B,r'\beta',CORAL,1.35))
        self.at(cue('b1c'))
        self.play(FadeOut(deg),FadeOut(corner),run_time=.3)
        self.at(cue('b1c','Alpha')-.1)
        self.play(Create(aA),FadeIn(lA),run_time=.35); self.sfx.append((self.t,'tick'))
        self.play(Create(aPa),FadeIn(lPa),run_time=.35); self.sfx.append((self.t,'tick'))
        self.at(cue('b1c','Beta')-.1)
        self.play(Create(bB),FadeIn(lB),run_time=.35); self.sfx.append((self.t,'tick'))
        self.play(Create(bPb),FadeIn(lPb),run_time=.35); self.sfx.append((self.t,'tick'))
        self.play(delta.smile(),run_time=.3)

        # ---------------- REHOOK 1 + BODY 2: angle sum ----------------
        self.at(cue('r1'))
        self.play(fills.animate.set_opacity(0),run_time=.3)
        self.remove(fills)
        big=always_redraw(lambda: Polygon(A,B,P(),color=YELLOW,stroke_width=14,fill_opacity=0))
        self.play(Create(big),run_time=.6); self.sfx.append((self.t,'whoosh'))
        self.bring_to_front(legs,radius,aA,aPa,bB,bPb,lA,lPa,lB,lPb,pt)
        Y1=-3.55; Y2=-4.55
        row1=VGroup(tex(r'\alpha',80,TEAL),tex('+',80),tex(r'\beta',80,CORAL),tex('+',80),tex(r'\alpha',80,TEAL),tex('+',80),tex(r'\beta',80,CORAL)).arrange(RIGHT,buff=.18)
        row1.move_to([.75,Y1,0])
        self.at(cue('b2a','alpha')-.1)
        srcs=[lA,lB,lPa,lPb]; order=[cue('b2a','alpha'),cue('b2a','beta'),cue('b2a','alpha',nth=2),cue('b2a','beta',nth=2)]
        for k,(src_,t) in enumerate(zip(srcs,order)):
            self.at(t-.1)
            anims=[TransformFromCopy(src_,row1[2*k])]
            if k>0: anims.append(FadeIn(row1[2*k-1]))
            self.play(*anims,run_time=.35); self.sfx.append((self.t,'tick'))
        eq180=VGroup(tex('=',80),tex(r'180^\circ',80)).arrange(RIGHT,buff=.2).next_to(row1,RIGHT,buff=.2)
        whole=VGroup(row1,eq180)
        self.at(cue('b2b','one eighty')-.1)
        self.play(whole.animate.move_to([.7,Y1,0]).scale_to_fit_width(min(whole.width,6.6)),run_time=.3)
        eq180.next_to(row1,RIGHT,buff=.2)
        self.play(FadeIn(eq180,shift=LEFT*.2),run_time=.35); self.sfx.append((self.t,'pop'))
        row2=VGroup(tex(r'2\alpha',80,TEAL),tex('+',80),tex(r'2\beta',80,CORAL),tex('=',80),tex(r'180^\circ',80)).arrange(RIGHT,buff=.2).move_to([.7,Y2,0])
        self.at(cue('b2b','two alpha')-.1)
        self.play(FadeIn(row2,shift=UP*.2),run_time=.4)
        row3=VGroup(tex(r'\alpha',90,TEAL),tex('+',90),tex(r'\beta',90,CORAL),tex('=',90),tex(r'90^\circ',90,TEAL)).arrange(RIGHT,buff=.22).move_to([.7,Y2,0])
        self.at(cue('b2c','Halve'))
        self.play(FadeOut(row1),FadeOut(eq180),row2.animate.move_to([.7,Y1,0]),run_time=.4)
        self.at(cue('b2c','ninety')-.25)
        self.play(FadeIn(row3,scale=1.3),run_time=.35); self.sfx.append((self.t,'stamp'))
        corner2=always_redraw(lambda: RightAngle(Line(P(),A),Line(P(),B),length=.42,color=YELLOW,stroke_width=8,quadrant=(1,1)))
        self.at(cue('b2c','corner')-.15)
        self.play(Create(corner2),Indicate(hl[2],color=TEAL,scale_factor=1.12),run_time=.6)
        self.sfx.append((self.t,'chime'))
        self.play(Flash(P(),color=YELLOW,line_length=.3,flash_radius=.6),run_time=.5)

        # ---------------- REHOOK 2 + BODY 3: drag ----------------
        live=always_redraw(lambda: VGroup(
            tex(r'\alpha=%d^\circ'%round(th.get_value()/2),70,TEAL),
            tex(r'\beta=%d^\circ'%round(90-th.get_value()/2),70,CORAL)).arrange(RIGHT,buff=.6).move_to([.7,Y1,0]))
        self.at(cue('r2'))
        self.play(FadeOut(row2),FadeIn(live),run_time=.35)
        self.play(delta.arm_to(P()),run_time=.35)
        self.at(cue('b3'))
        self.sfx.append((self.t,'whoosh'))
        self.play(th.animate.set_value(150.),run_time=max(.3,cue('b3','beta')-self.t),rate_func=smooth)
        self.play(th.animate.set_value(35.),run_time=max(.3,cue('b3','but')-self.t),rate_func=smooth)
        self.sfx.append((self.t,'whoosh'))
        self.play(th.animate.set_value(120.),Indicate(row3,color=YELLOW,scale_factor=1.08),run_time=1.4,rate_func=smooth)
        self.play(delta.arm_rest(),run_time=.3)

        # ---------------- CLOSE: honest limit ----------------
        self.at(cue('c1','two ends')-.2)
        self.play(th.animate.set_value(177.),run_time=1.0,rate_func=smooth)
        self.play(th.animate.set_value(3.),run_time=1.4,rate_func=smooth)
        ring=VGroup(*[Circle(radius=.4,color=CORAL,stroke_width=8).move_to(X) for X in (A,B)])
        self.play(Create(ring),run_time=.4); self.sfx.append((self.t,'pop'))
        self.play(th.animate.set_value(90.),FadeOut(ring),run_time=.5,rate_func=smooth)

        # ---------------- CTA ----------------
        self.at(cue('cta')-.1)
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),run_time=.2)
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.05),run_time=.15)
        self.play(delta.arm_rest(),run_time=.2)
        self.at(cue('cta','every triangle')-.1)
        tri_next=VGroup(tex(r'\alpha',90,TEAL),tex('+',90),tex(r'\beta',90,CORAL),tex('+',90),tex(r'\gamma',90,YELLOW),tex('=',90),tex(r'180^\circ',90),tex('?',90,CORAL)).arrange(RIGHT,buff=.18).move_to([.7,Y2,0])
        self.play(FadeOut(VGroup(live,row3)),run_time=.3)
        self.play(FadeIn(tri_next,shift=UP*.2),big.animate.set_stroke(width=18),run_time=.6); self.sfx.append((self.t,'chime'))
        self.at(TOTAL-.05)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t},indent=1))

    @property
    def t(self):
        return self.renderer.time

    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))

    def thought_bubble(self,delta):
        head=delta.head.get_center()
        main=Ellipse(width=2.6,height=1.3,color=INK,stroke_width=5,fill_color='#FFFDF6',fill_opacity=1).move_to(head+UP*1.55+RIGHT*1.3)
        puffs=VGroup(Circle(radius=.1,color=INK,stroke_width=4,fill_color='#FFFDF6',fill_opacity=1).move_to(head+UP*.45+RIGHT*.45),
                     Circle(radius=.16,color=INK,stroke_width=4,fill_color='#FFFDF6',fill_opacity=1).move_to(head+UP*.8+RIGHT*.75))
        return VGroup(main,puffs)
