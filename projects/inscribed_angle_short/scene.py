"""Inscribed angle theorem — 'Five angles. Five spots. All exactly 35°.'

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py InscribedShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py InscribedShort

Every readout is computed from the drawn points (angle between PA and PB). The proof is
exact: the x-wedge at P is translated to O (its ray PO continues as OD), the x-wedge at A
is rotated 180° about the midpoint of OA (alternate angle); together they fill angle AOD = 2x.
Same for y with B. Hook rules: RETENTION_PLAYBOOK.md (Thales lesson).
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


def spring(t):
    return 1-np.exp(-6.5*t)*np.cos(10.5*t) if t<1 else 1.


def tex(s,size=72,color=INK): return MathTex(s,font_size=size,color=color)
def words(s,size=104,color=INK): return Text(s,font=SANS,font_size=size,color=color,weight=HEAVY)


def fit(m,w=8.2):
    if m.width>w: m.scale_to_fit_width(w)
    return m


O=np.array([0.,.55,0.]); R=3.55
def pt(deg): return O+R*np.array([np.cos(np.radians(deg)),np.sin(np.radians(deg)),0])
def unit(v): return v/np.linalg.norm(v)
def ang(P,A,B):
    a,b=unit(A-P),unit(B-P); return np.degrees(np.arccos(np.clip(np.dot(a,b),-1,1)))


def wedge(V,P1,P2,r,color,op=.88,stroke=3):
    a1=np.arctan2(*(P1-V)[1::-1]); a2=np.arctan2(*(P2-V)[1::-1])
    d=(a2-a1+PI)%(2*PI)-PI
    pts=[V]+[V+r*np.array([np.cos(a1+d*t),np.sin(a1+d*t),0]) for t in np.linspace(0,1,24)]
    return Polygon(*pts,stroke_color=INK,stroke_width=stroke,fill_color=color,fill_opacity=op)


class InscribedShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        HY=5.6
        rings=VGroup(*[Circle(radius=R+d,color=TEAL,stroke_width=2,stroke_opacity=.07).move_to(O) for d in (.8,1.6)])
        circle=Circle(radius=R,color=INK,stroke_width=12).move_to(O)
        floor=Line([-4.6,-3.75,0],[-3.0,-3.75,0],color=INK,stroke_width=24)
        delta=DeltaCharacter().scale(1.0); delta.move_to([-3.85,0,0]); delta.shift(UP*(-3.75+.13-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        def blink(m):
            t=self.renderer.time%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        delta.eyes.add_updater(blink)

        aA=ValueTracker(-125.); aB=ValueTracker(-55.)
        A=lambda: pt(aA.get_value()); B=lambda: pt(aB.get_value())
        FINAL=[195.,150.,105.,60.,15.]; START=[f-40. for f in FINAL]
        th=[ValueTracker(v) for v in START]
        op=[ValueTracker(1.) for _ in FINAL]
        lab_op=[ValueTracker(0.) for _ in FINAL]

        chord=always_redraw(lambda: Line(A(),B(),color=TEAL,stroke_width=11))
        ends=always_redraw(lambda: VGroup(Dot(A(),radius=.14,color=INK),Dot(B(),radius=.14,color=INK)))
        def spoke(i):
            def f():
                P=pt(th[i].get_value()); o=op[i].get_value()
                return VGroup(Line(P,A(),color=INK,stroke_width=6,stroke_opacity=.6*o),Line(P,B(),color=INK,stroke_width=6,stroke_opacity=.6*o),
                              wedge(P,A(),B(),.8,CORAL,.92*o,3*o),Dot(P,radius=.15,color=CORAL,fill_opacity=o))
            return always_redraw(f)
        def readout(i):
            def f():
                P=pt(th[i].get_value()); bis=unit(unit(A()-P)+unit(B()-P))
                return tex(f'{ang(P,A(),B()):.0f}^\\circ',66,CORAL).move_to(P+bis*1.45).set_opacity(lab_op[i].get_value())
            return always_redraw(f)
        spokes=[spoke(i) for i in range(5)]; reads=[readout(i) for i in range(5)]

        h0=fit(words('They look different.',96)).move_to([0,HY,0])
        self.add(rings,circle,floor,delta,*spokes,chord,ends,*reads,h0)

        # ---------------- HOOK v2: contradiction + visible proof by ~2.5 s ----------------
        self.hit('stamp',0.); self.hit('whoosh',0.)
        self.play(*[th[i].animate(rate_func=spring,run_time=.7+.05*i).set_value(FINAL[i]) for i in range(5)],run_time=.9)
        # cut the five angles out and stack them: they overlap exactly
        T=np.array([0.,-1.05,0.])
        def stacker(i):
            P=pt(FINAL[i]); Aa,Bb=pt(-125.),pt(-55.)
            w=wedge(P,Aa,Bb,.8,CORAL,.92,4); bis=unit(unit(Aa-P)+unit(Bb-P))
            rot=PI/2-np.arctan2(bis[1],bis[0]); start=w.copy()
            def upd(m,a):
                a=smooth(a); m.become(start.copy().rotate(rot*a,about_point=P).scale(1+1.5*a,about_point=P).shift((T-P)*a))
            return w,UpdateFromAlphaFunc(w,upd)
        pairs=[stacker(i) for i in range(5)]
        self.at(cue('h2','identical')-.35)
        self.hit('whoosh')
        self.play(LaggedStart(*[a_ for _,a_ in pairs],lag_ratio=.13),
                  Succession(FadeOut(h0,run_time=.1),FadeIn(h1v:=fit(words('Identical.',120,CORAL)).move_to([0,HY,0]),scale=1.4,run_time=.2)),run_time=.85)
        for k in range(5): self.hit('pop',self.t-.55+.11*k)
        stack=VGroup(*[w for w,_ in pairs])
        x5=tex(r'\times 5',96,INK).next_to(stack,RIGHT,buff=.35)
        self.play(FadeIn(x5,scale=1.5),stack.animate.set_stroke(YELLOW,width=8),Flash(T+UP*1.0,color=YELLOW,line_length=.35,flash_radius=1.4),run_time=.35); self.hit('stamp')
        t35=cue('h2','Thirty')
        self.at(t35-.1)
        self.play(FadeOut(VGroup(stack,x5),scale=.8),run_time=.25)
        for k in range(5):
            self.play(lab_op[k].animate.set_value(1.),run_time=.1); self.hit('pop')
        hl=fit(VGroup(words('all',100),tex(r'35^\circ',140,CORAL)).arrange(RIGHT,buff=.35)).move_to([0,HY,0])
        self.at(cue('h2','every')-.05)
        self.play(Succession(FadeOut(h1v,run_time=.1),FadeIn(hl,scale=1.4,run_time=.2)),run_time=.3); self.hit('stamp')
        # drag one: readout locked
        self.at(cue('h3')-.05)
        self.hit('whoosh')
        self.play(th[2].animate.set_value(140.),run_time=.55,rate_func=smooth)
        self.play(th[2].animate.set_value(75.),run_time=.6,rate_func=smooth)
        self.play(th[2].animate.set_value(105.),run_time=.4,rate_func=smooth); self.hit('click')

        # ---------------- LOCK-IN ----------------
        h1=fit(VGroup(words('the rule behind',80),words('Thales’ 90°',96,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('l1'))
        self.play(Succession(FadeOut(hl,shift=UP*.3,run_time=.14),FadeIn(h1,shift=UP*.3,run_time=.22)),run_time=.35); self.hit('swipe')
        self.at(cue('l1','one line')-.1)
        self.play(delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),run_time=.25)
        self.play(delta.arm_rest(),run_time=.25)

        # ---------------- BODY 1: radii, isosceles ----------------
        P=pt(105.); Av=pt(-125.); Bv=pt(-55.)
        self.at(cue('b1a'))
        self.play(*[op[i].animate.set_value(.12) for i in (0,1,3,4)],*[lab_op[i].animate.set_value(0) for i in range(5)],run_time=.4)
        radii=VGroup(*[Line(O,X,color=TEAL,stroke_width=9) for X in (P,Av,Bv)]); odot=Dot(O,radius=.13,color=INK)
        h2=fit(VGroup(words('one line:',80),words('the center',96,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('b1a','center')-.1)
        self.play(Succession(FadeOut(h1,shift=UP*.3,run_time=.14),FadeIn(h2,shift=UP*.3,run_time=.22)),FadeIn(odot,scale=2),run_time=.3); self.hit('pop')
        self.play(LaggedStart(*[Create(r) for r in radii],lag_ratio=.25),run_time=.7); self.hit('swipe')
        def tick(X):
            mid=(O+X)/2; d=unit(X-O); n=np.array([-d[1],d[0],0]); return Line(mid-n*.22,mid+n*.22,color=INK,stroke_width=7)
        ticks=VGroup(*[tick(X) for X in (P,Av,Bv)])
        self.at(cue('b1b','Every radius')-.05)
        self.play(FadeIn(ticks,scale=1.5),run_time=.3); self.hit('click')
        shade=VGroup(Polygon(P,O,Av,stroke_width=0,fill_color=TEAL,fill_opacity=.16),Polygon(P,O,Bv,stroke_width=0,fill_color=YELLOW,fill_opacity=.22))
        self.at(cue('b1b','isosceles')-.1)
        self.play(FadeIn(shade),run_time=.35)
        xP=wedge(P,Av,O,.85,TEAL); xA=wedge(Av,P,O,.85,TEAL); yP=wedge(P,O,Bv,.85,YELLOW); yB=wedge(Bv,O,P,.85,YELLOW)
        def lbl(V,X,Y,s,c,r=1.25):
            return tex(s,64,c).move_to(V+unit(unit(X-V)+unit(Y-V))*r)
        lx=[lbl(P,Av,O,'x',TEAL),lbl(Av,P,O,'x',TEAL)]; ly=[lbl(P,O,Bv,'y',GOLD),lbl(Bv,O,P,'y',GOLD)]
        self.at(cue('b1b','X and')-.1)
        self.play(op[2].animate.set_value(.0),FadeIn(xP),FadeIn(xA),FadeIn(lx[0]),FadeIn(lx[1]),run_time=.35); self.hit('pop')
        # keep P's lines visible while its coral wedge is replaced by x and y
        pl=VGroup(Line(P,Av,color=INK,stroke_width=7),Line(P,Bv,color=INK,stroke_width=7),Dot(P,radius=.15,color=CORAL))
        self.add(pl); self.bring_to_front(xP,xA,lx[0],lx[1])
        self.at(cue('b1b','Y and')-.1)
        self.play(FadeIn(yP),FadeIn(yB),FadeIn(ly[0]),FadeIn(ly[1]),run_time=.35); self.hit('pop')

        # ---------------- REHOOK 1 + BODY 2: slide to the center ----------------
        D=O+(O-P)*1.0
        dline=DashedLine(O,O+unit(O-P)*R,color=INK,stroke_width=6,dash_length=.16)
        h3=fit(VGroup(words('slide them to',80),words('the center',96,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('r1'))
        self.play(Succession(FadeOut(h2,shift=UP*.3,run_time=.14),FadeIn(h3,shift=UP*.3,run_time=.22)),Create(dline),run_time=.4); self.hit('swipe')
        xP2,xA2=xP.copy(),xA.copy()
        self.at(cue('b2a')-.05)
        self.hit('whoosh')
        self.play(xP2.animate(rate_func=smooth).shift(O-P),run_time=.7)
        self.play(Rotate(xA2,PI,about_point=(O+Av)/2),run_time=.7,rate_func=smooth); self.hit('pop')
        two_x=tex('2x',66,TEAL).move_to(O+unit(unit(Av-O)+unit(D-O))*1.25)
        self.at(cue('b2a','Two x')-.1)
        self.play(FadeIn(two_x,scale=1.5),run_time=.3); self.hit('stamp')
        yP2,yB2=yP.copy(),yB.copy()
        self.at(cue('b2b')-.05)
        self.hit('whoosh')
        self.play(yP2.animate(rate_func=smooth).shift(O-P),run_time=.6)
        self.play(Rotate(yB2,PI,about_point=(O+Bv)/2),run_time=.6,rate_func=smooth); self.hit('pop')
        two_y=tex('2y',66,GOLD).move_to(O+unit(unit(Bv-O)+unit(D-O))*1.25)
        self.at(cue('b2b','Two y')-.1)
        self.play(FadeIn(two_y,scale=1.5),run_time=.3); self.hit('stamp')
        row1=VGroup(words('center',60,TEAL),tex(r'=2x+2y',80)).arrange(RIGHT,buff=.25)
        row2=VGroup(words('edge',60,CORAL),tex(r'=\ x+y',80)).arrange(RIGHT,buff=.25)
        rows=VGroup(row1,row2).arrange(DOWN,aligned_edge=LEFT,buff=.3).move_to([.85,-4.4,0])
        self.at(cue('b2c'))
        self.play(FadeIn(row1,shift=UP*.2),run_time=.35); self.hit('click')
        self.at(cue('b2c','The edge')-.1)
        self.play(FadeIn(row2,shift=UP*.2),run_time=.35); self.hit('click')
        half=fit(VGroup(words('exactly',84),words('half',110,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('b2c','Exactly half')-.1)
        self.play(Succession(FadeOut(h3,shift=UP*.3,run_time=.14),FadeIn(half,scale=1.4,run_time=.22)),run_time=.3); self.hit('stamp')

        # ---------------- every point gets half of 70 ----------------
        cen=always_redraw(lambda: VGroup(wedge(O,A(),B(),.9,TEAL,.85),
                                         tex(f'{ang(O,A(),B()):.0f}^\\circ',58,INK).move_to(O+unit(unit(A()-O)+unit(B()-O))*1.55)))
        self.at(cue('b2d'))
        self.play(FadeOut(VGroup(xP,xA,yP,yB,xP2,xA2,yP2,yB2,*lx,*ly,two_x,two_y,shade,ticks,dline,pl)),
                  FadeOut(VGroup(radii[0])),op[2].animate.set_value(1.),run_time=.4)
        self.add(cen); self.bring_to_front(chord,ends,odot)
        self.hit('pop')
        h4=fit(VGroup(tex(r'70^\circ',120,TEAL),words('→',90),tex(r'35^\circ',120,CORAL)).arrange(RIGHT,buff=.35)).move_to([0,HY,0])
        self.at(cue('b2d','thirty')-.15)
        self.play(Succession(FadeOut(half,shift=UP*.3,run_time=.14),FadeIn(h4,shift=UP*.3,run_time=.22)),*[op[i].animate.set_value(1.) for i in range(5)],run_time=.35)
        for k in range(5):
            self.play(lab_op[k].animate.set_value(1.),run_time=.09); self.hit('pop')

        # ---------------- REHOOK 2 + Thales callback ----------------
        self.at(cue('r2'))
        h5=fit(VGroup(words('center =',90),tex(r'180^\circ',120,TEAL),words('?',100,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.play(Succession(FadeOut(h4,shift=UP*.3,run_time=.14),FadeIn(h5,shift=UP*.3,run_time=.22)),FadeOut(rows),*[op[i].animate.set_value(0) for i in (0,1,3,4)],
                  *[lab_op[i].animate.set_value(0) for i in (0,1,3,4)],run_time=.35); self.hit('swipe')
        self.remove(*[spokes[i] for i in (0,1,3,4)],*[reads[i] for i in (0,1,3,4)])
        self.riser(1.4)
        self.play(aA.animate.set_value(-180.),aB.animate.set_value(0.),th[2].animate.set_value(90.),
                  FadeOut(VGroup(radii[1],radii[2])),run_time=1.5,rate_func=smooth); self.hit('ding')
        Pt=pt(90.)
        ra=RightAngle(Line(Pt,pt(180)),Line(Pt,pt(0)),length=.45,color=YELLOW,stroke_width=9,quadrant=(1,1))
        h6=fit(VGroup(words('half = 90°',96),words('= Thales',96,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('b3a','ninety')-.1)
        self.play(Succession(FadeOut(h5,shift=UP*.3,run_time=.14),FadeIn(h6,shift=UP*.3,run_time=.22)),Create(ra),delta.smile(),run_time=.4); self.hit('stamp')
        # honest limit: the other side of the chord
        self.at(cue('b3b'))
        self.play(FadeOut(ra),aA.animate.set_value(-125.),aB.animate.set_value(-55.),th[2].animate.set_value(105.),run_time=.8,rate_func=smooth)
        qa=ValueTracker(-90.)
        Q=lambda: pt(qa.get_value())
        lower=always_redraw(lambda: VGroup(Line(Q(),A(),color=INK,stroke_width=7),Line(Q(),B(),color=INK,stroke_width=7),
                                          wedge(Q(),A(),B(),.5,GOLD,.9),Dot(Q(),radius=.15,color=GOLD),
                                          tex(f'{ang(Q(),A(),B()):.0f}^\\circ',54,INK).next_to(Q(),DOWN,buff=.3)))
        h7=fit(VGroup(words('other side:',84),tex(r'145^\circ',120,GOLD)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('b3b','below')-.1)
        self.play(FadeIn(lower),run_time=.35); self.hit('pop')
        self.at(cue('b3b','One forty')-.15)
        self.play(Succession(FadeOut(h6,shift=UP*.3,run_time=.14),FadeIn(h7,scale=1.3,run_time=.22)),run_time=.3); self.hit('stamp')
        self.play(qa.animate.set_value(-75.),run_time=.4,rate_func=there_and_back)

        # ---------------- CTA → loop to frame 0 ----------------
        self.at(cue('cta'))
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),FadeOut(lower),run_time=.2)
        self.play(delta.arm_rest(),run_time=.2)
        self.remove(cen)
        self.play(FadeOut(VGroup(odot,h7)),run_time=.2)
        self.add(*spokes[:2],*spokes[3:],*reads[:2],*reads[3:])
        for i in range(5): op[i].set_value(1.)
        h0e=h0.copy()
        self.hit('whoosh')
        self.play(*[th[i].animate.set_value(START[i]) for i in range(5)],*[lab_op[i].animate.set_value(0) for i in range(5)],
                  FadeIn(h0e),run_time=max(.4,TOTAL-self.t-.02),rate_func=rush_into)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def riser(self,d): self.sfx.append((self.t,f'riser:{d}'))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
