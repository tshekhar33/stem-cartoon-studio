"""Varignon's theorem — 'This shape is a total mess. Join its midpoints: a perfect parallelogram.'

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py VarignonShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py VarignonShort

Quadrilateral ABCD from 8 trackers; midpoints P,Q,R,S of AB,BC,CD,DA. Midpoint theorem:
PQ = RS = AC/2 (parallel), QR = SP = BD/2 (parallel), so PQRS is a parallelogram for any
quadrilateral (convex, concave or crossed). Area(PQRS) = Area(ABCD)/2 for simple (non-crossed)
quadrilaterals; for crossed ones the enclosed area is the two lobes and the ratio is not 1/2.
All readouts are computed from the current corners.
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
BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'; GOLD='#D9A21B'; PAPER='#FFFDF6'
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


def tex(s,size=72,color=INK): return MathTex(s,font_size=size,color=color)
def words(s,size=100,color=INK): return Text(s,font=SANS,font_size=size,color=color,weight=HEAVY)
def fit(m,w=8.2):
    if m.width>w: m.scale_to_fit_width(w)
    return m
def unit(v): return v/np.linalg.norm(v)
def swap(old,new,mode='shift'):
    kw=dict(shift=UP*.3) if mode=='shift' else dict(scale=1.35)
    return Succession(FadeOut(old,shift=UP*.3,run_time=.14),FadeIn(new,run_time=.22,**kw))


def shoelace(pts):
    x=[p[0] for p in pts]; y=[p[1] for p in pts]
    return .5*(sum(x[i]*y[(i+1)%len(pts)]-x[(i+1)%len(pts)]*y[i] for i in range(len(pts))))


def seg_cross(p1,p2,p3,p4):
    d=lambda a,b,c: (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return d(p1,p2,p3)*d(p1,p2,p4)<0 and d(p3,p4,p1)*d(p3,p4,p2)<0


def inter(p1,p2,p3,p4):
    a=p2-p1; b=p4-p3; t=np.cross(p3-p1,b)[2]/np.cross(a,b)[2]; return p1+a*t


def true_area(A,B,C,D):
    """Enclosed area: shoelace for simple quads; sum of the two lobes for crossed ones."""
    if seg_cross(A,B,C,D):
        X=inter(A,B,C,D); return abs(shoelace([X,B,C]))+abs(shoelace([X,D,A]))
    if seg_cross(B,C,D,A):
        X=inter(B,C,D,A); return abs(shoelace([A,B,X]))+abs(shoelace([X,C,D]))
    return abs(shoelace([A,B,C,D]))


BASE=[np.array(p+(0.,)) for p in ((-3.4,2.6),(3.4,4.15),(2.35,-3.0),(-1.55,-1.5))]
WOB=[(.7,.9,.3,1.1,.5,.2),(.6,1.2,1.4,.8,.7,2.1),(.75,.8,2.3,1.3,.6,.9),(.65,1.05,.7,.95,.7,1.7)]


def wobble(i,t):
    a,f,ph,g,b,ps=WOB[i]
    return BASE[i]+1.3*np.array([a*np.sin(2*np.pi*f*t*.55+ph),b*np.cos(2*np.pi*g*t*.55+ps),0])


class VarignonShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        HY=5.65
        floor=Line([-4.6,-3.9,0],[-3.25,-3.9,0],color=INK,stroke_width=22)
        delta=DeltaCharacter().scale(.95); delta.move_to([-3.95,0,0]); delta.shift(UP*(-3.9+.12-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        def blink(m):
            t=self.renderer.time%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        delta.eyes.add_updater(blink)

        X=[ValueTracker(wobble(i,0)[0]) for i in range(4)]; Y=[ValueTracker(wobble(i,0)[1]) for i in range(4)]
        V=lambda i: np.array([X[i].get_value(),Y[i].get_value(),0])
        def mids():
            A,B,C,D=[V(i) for i in range(4)]; return (A+B)/2,(B+C)/2,(C+D)/2,(D+A)/2
        quad=always_redraw(lambda: Polygon(*[V(i) for i in range(4)],stroke_color=INK,stroke_width=12,fill_color=PAPER,fill_opacity=1))
        corners=always_redraw(lambda: VGroup(*[Dot(V(i),radius=.14,color=INK) for i in range(4)]))
        mid_op=ValueTracker(0.); draw=ValueTracker(0.); mark_op=ValueTracker(0.); fill_op=ValueTracker(0.)
        def inner():
            P,Q,R,S=mids(); k=draw.get_value(); g=VGroup()
            if fill_op.get_value()>.01: g.add(Polygon(P,Q,R,S,stroke_width=0,fill_color=YELLOW,fill_opacity=.45*fill_op.get_value()))
            if k>.01:
                for (a,b),c in zip(((P,Q),(Q,R),(R,S),(S,P)),(TEAL,CORAL,TEAL,CORAL)):
                    g.add(Line(a,a+(b-a)*k,color=c,stroke_width=11))
            if mark_op.get_value()>.01:
                for (a,b),c,n in zip(((P,Q),(Q,R),(R,S),(S,P)),(TEAL,CORAL,TEAL,CORAL),(1,2,1,2)):
                    d=unit(b-a); nn=np.array([-d[1],d[0],0]); m=(a+b)/2
                    if c==TEAL and np.dot(d,unit(V(2)-V(0)))<0: d=-d
                    if c==CORAL and np.dot(d,unit(V(3)-V(1)))<0: d=-d
                    nn=np.array([-d[1],d[0],0])
                    for j in range(n):
                        tip=m+d*(.14*j)
                        g.add(VMobject(stroke_color=INK,stroke_width=6,stroke_opacity=mark_op.get_value()).set_points_as_corners([tip-d*.18+nn*.16,tip,tip-d*.18-nn*.16]))
            if mid_op.get_value()>.01:
                for M in (P,Q,R,S): g.add(Dot(M,radius=.16,color=GOLD,fill_opacity=mid_op.get_value()).set_stroke(INK,3,opacity=mid_op.get_value()))
            return g
        inn=always_redraw(inner)
        ratio_op=ValueTracker(0.)
        def ratio():
            A,B,C,D=[V(i) for i in range(4)]; P,Q,R,S=mids()
            r=abs(shoelace([P,Q,R,S]))/true_area(A,B,C,D); ok=abs(r-.5)<.005
            g=VGroup(words('inside ÷ outside =',46,INK),tex(f'{r:.2f}',90,INK if ok else CORAL)).arrange(RIGHT,buff=.25).move_to([.35,-4.25,0])
            return g.set_opacity(ratio_op.get_value())
        rat=always_redraw(ratio)

        h0=fit(words('Messy shape.',112)).move_to([0,HY,0])
        self.add(floor,delta,quad,inn,corners,rat,h0)

        # ---------------- HOOK: wobbling from frame 0 ----------------
        clock=ValueTracker(0.)
        def drive(m):
            t=clock.get_value()
            for i in range(4):
                p=wobble(i,t); X[i].set_value(p[0]); Y[i].set_value(p[1])
        drv=Mobject(); drv.add_updater(drive); self.add(drv)
        self.hit('whoosh',0.); self.hit('stamp',0.)
        def run_clock(t_end,rate=linear):
            d=max(.1,t_end-self.t); self.play(clock.animate(rate_func=rate).set_value(clock.get_value()+d),run_time=d)
        run_clock(cue('h2','midpoints')-.1)
        self.play(mid_op.animate.set_value(1.),clock.animate.set_value(clock.get_value()+.3),run_time=.3,rate_func=linear)
        for k in range(4): self.hit('pop',self.t-.3+.07*k)
        self.play(draw.animate.set_value(1.),clock.animate.set_value(clock.get_value()+.45),run_time=.45,rate_func=linear); self.hit('swipe')
        # freeze; slide one inner side onto its opposite: exact match
        drv.clear_updaters(); self.remove(drv)
        P,Q,R,S=mids()
        cp=Line(P,Q,color=YELLOW,stroke_width=16)
        self.play(FadeIn(cp),run_time=.12)
        self.hit('whoosh')
        self.play(cp.animate.shift((R+S)/2-(P+Q)/2),run_time=.5,rate_func=smooth); self.hit('stamp')
        perfect=fit(words('Perfect.',118,TEAL)).move_to([0,HY,0])
        self.play(swap(h0,perfect,'scale'),Flash((R+S)/2,color=YELLOW,line_length=.3,flash_radius=.6),run_time=.36)
        self.play(FadeOut(cp),mark_op.animate.set_value(1.),run_time=.3); self.hit('click')
        always=fit(VGroup(words('always a',90),words('parallelogram',96,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('h2','parallelogram')-.2)
        self.play(swap(perfect,always),run_time=.36); self.hit('swipe')

        # drag corners, incl. a dent (concave)
        self.at(cue('h3')-.05)
        self.hit('whoosh')
        self.play(X[1].animate.set_value(3.3),Y[1].animate.set_value(4.3),X[3].animate.set_value(-2.8),Y[3].animate.set_value(-1.6),run_time=.8,rate_func=smooth)
        self.play(X[0].animate.set_value(-2.0),Y[0].animate.set_value(3.6),X[2].animate.set_value(2.2),Y[2].animate.set_value(-2.3),run_time=.8,rate_func=smooth); self.hit('click')
        cave=fit(VGroup(words('even',90),words('caved in',100,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('h3','Even')-.1)
        self.play(swap(always,cave),X[2].animate.set_value(.1),Y[2].animate.set_value(1.0),run_time=.9,rate_func=smooth); self.hit('stamp')

        # ---------------- LOCK-IN ----------------
        self.at(cue('l1'))
        self.play(*[X[i].animate.set_value(BASE[i][0]) for i in range(4)],*[Y[i].animate.set_value(BASE[i][1]) for i in range(4)],
                  delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),run_time=.8,rate_func=smooth); self.hit('whoosh')
        self.play(delta.arm_rest(),run_time=.25)
        one=fit(VGroup(words('one',100),words('diagonal',110,TEAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('l1','One diagonal')-.1)
        self.play(swap(cave,one,'scale'),run_time=.36); self.hit('stamp')

        # ---------------- BODY 1: midpoint theorem on one diagonal ----------------
        A,B,C,D=[BASE[i] for i in range(4)]; P,Q,R,S=(A+B)/2,(B+C)/2,(C+D)/2,(D+A)/2
        diagAC=DashedLine(A,C,color=TEAL,stroke_width=8,dash_length=.18)
        labs=VGroup(*[tex(n,60,INK).move_to(p+unit(p-sum(BASE)/4)*.45) for n,p in zip('ABCD',BASE)])
        self.at(cue('b1a','diagonal')-.15)
        self.play(Create(diagAC),FadeIn(labs),run_time=.6); self.hit('swipe')
        t1=Polygon(A,B,C,stroke_width=0,fill_color=TEAL,fill_opacity=.18)
        self.at(cue('b1b','this triangle')-.1)
        self.play(FadeIn(t1),run_time=.35); self.hit('pop')
        pq=Line(P,Q,color=TEAL,stroke_width=18)
        self.at(cue('b1b','line joining')-.1)
        self.play(Create(pq),run_time=.4); self.hit('click')
        par=fit(VGroup(words('parallel',96,TEAL),words('& half',96)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('b1b','parallel')-.1)
        self.play(swap(one,par),run_time=.36); self.hit('swipe')
        c1=pq.copy(); c2=pq.copy()
        M=(A+C)/2
        self.at(cue('b1b','exactly half')-.2)
        self.hit('whoosh')
        self.play(c1.animate.shift(A-P),c2.animate.shift(M-P),run_time=.7,rate_func=smooth); self.hit('stamp')
        half2=tex(r'\times 2',90,INK).next_to(diagAC.get_center(),UR,buff=.3)
        self.play(FadeIn(half2,scale=1.5),run_time=.3)
        t2=Polygon(A,C,D,stroke_width=0,fill_color=TEAL,fill_opacity=.18)
        rs=Line(R,S,color=TEAL,stroke_width=18)
        self.at(cue('b1c'))
        self.play(FadeOut(VGroup(c1,c2,half2)),FadeOut(t1),FadeIn(t2),run_time=.4); self.hit('pop')
        self.at(cue('b1c','Same rule')-.1)
        self.play(Create(rs),run_time=.4); self.hit('click')
        c3=rs.copy()
        self.play(c3.animate.shift(A-S),run_time=.6,rate_func=smooth); self.hit('stamp')
        self.play(FadeOut(c3),run_time=.25)

        # ---------------- REHOOK: twins ----------------
        twins=fit(VGroup(words('twin',100),words('sides',100,TEAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('r1'))
        self.play(swap(par,twins,'scale'),FadeOut(t2),run_time=.36); self.hit('stamp')
        tw=pq.copy().set_color(YELLOW)
        self.hit('whoosh')
        self.play(tw.animate.shift((R+S)/2-(P+Q)/2),run_time=.7,rate_func=smooth); self.hit('ding')
        self.play(FadeOut(tw),run_time=.2)

        # ---------------- BODY 2: other diagonal ----------------
        diagBD=DashedLine(B,D,color=CORAL,stroke_width=8,dash_length=.18)
        qr=Line(Q,R,color=CORAL,stroke_width=18); sp=Line(S,P,color=CORAL,stroke_width=18)
        other=fit(VGroup(words('other',96),words('diagonal',104,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('b2a','other diagonal')-.1)
        self.play(swap(twins,other),Create(diagBD),run_time=.6); self.hit('swipe')
        self.play(Create(qr),Create(sp),run_time=.4); self.hit('click')
        tw2=qr.copy().set_color(YELLOW)
        self.at(cue('b2a','other two')-.1)
        self.play(tw2.animate.shift((S+P)/2-(Q+R)/2),run_time=.6,rate_func=smooth); self.hit('ding')
        self.play(FadeOut(tw2),run_time=.2)
        par2=fit(VGroup(words('2 parallel pairs',90),words('= parallelogram',90,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('b2b'))
        self.play(swap(other,par2),FadeOut(VGroup(pq,rs,qr,sp)),run_time=.36); self.hit('stamp')
        self.play(FadeOut(VGroup(diagAC,diagBD,labs)),run_time=.3)
        self.at(cue('b2b','every time')-.25)
        self.hit('whoosh')
        self.play(X[0].animate.set_value(-3.3),Y[0].animate.set_value(3.4),X[2].animate.set_value(2.0),Y[2].animate.set_value(.6),run_time=.8,rate_func=smooth)
        self.play(*[X[i].animate.set_value(BASE[i][0]) for i in range(4)],*[Y[i].animate.set_value(BASE[i][1]) for i in range(4)],run_time=.7,rate_func=smooth); self.hit('click')

        # ---------------- REHOOK 2 + BONUS: area exactly half ----------------
        bonus=fit(words('bonus:',110,GOLD)).move_to([0,HY,0])
        self.at(cue('r2'))
        self.play(swap(par2,bonus,'scale'),fill_op.animate.set_value(1.),ratio_op.animate.set_value(1.),run_time=.4); self.hit('stamp')
        halfa=fit(VGroup(words('area =',96),words('exactly half',96,GOLD)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('b3','exactly half')-.15)
        self.play(swap(bonus,halfa),run_time=.36); self.hit('ding')
        self.hit('whoosh')
        self.play(X[1].animate.set_value(3.2),Y[1].animate.set_value(2.6),X[3].animate.set_value(-2.6),Y[3].animate.set_value(-1.2),run_time=.9,rate_func=smooth)
        # honest limit: crossed edges
        self.at(cue('b3','As long')-.1)
        cross=fit(VGroup(words('edges cross:',90),words('breaks',100,CORAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.hit('whoosh')
        bow=((-3.4,2.0),(2.5,-2.6),(2.1,3.3),(-2.0,-.7))
        self.play(*[X[i].animate.set_value(bow[i][0]) for i in range(4)],*[Y[i].animate.set_value(bow[i][1]) for i in range(4)],run_time=.9,rate_func=smooth)
        self.play(swap(halfa,cross),delta.surprised(),run_time=.36); self.hit('stamp')

        # ---------------- CTA → loop back to frame 0 ----------------
        self.at(cue('cta'))
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),delta.smile(),run_time=.2)
        self.play(delta.arm_rest(),run_time=.2)
        h0e=h0.copy()
        self.hit('whoosh')
        d=max(.4,TOTAL-self.t-.02)
        self.play(*[X[i].animate.set_value(wobble(i,0)[0]) for i in range(4)],*[Y[i].animate.set_value(wobble(i,0)[1]) for i in range(4)],
                  fill_op.animate.set_value(0.),ratio_op.animate.set_value(0.),mark_op.animate.set_value(0.),draw.animate.set_value(0.),mid_op.animate.set_value(0.),
                  Succession(FadeOut(cross,run_time=.15),FadeIn(h0e,run_time=.25)),run_time=d,rate_func=smooth)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
