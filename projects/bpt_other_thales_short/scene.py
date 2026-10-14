"""Basic Proportionality Theorem (NCERT Class 10 'Thales theorem') — 'Two different ratios. Always equal.'

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py BPTShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py BPTShort

Triangle ABC; D on AB, E on AC with DE ∥ BC (D = A + t(B−A), E = A + (t+tilt)(C−A)).
Ratios AD/DB and AE/EC are measured from the drawn lengths every frame. NCERT area proof:
ar(ADE)/ar(BDE) = AD/DB and ar(ADE)/ar(CDE) = AE/EC (same heights); ar(BDE) = ar(CDE)
(same base DE, apexes on BC ∥ DE) — shown by sliding the apex along BC with a live area readout.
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
def area(*p): return abs(.5*np.cross(p[1]-p[0],p[2]-p[0])[2])
def foot(P,a,b):
    d=unit(b-a); return a+np.dot(P-a,d)*d


A=np.array([-.6,4.0,0]); B=np.array([-2.9,-1.7,0]); C=np.array([3.5,-1.7,0])
T0=.52


def hook_t(s): return T0+.2*np.sin(2*np.pi*s/2.6)


class BPTShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        HY=5.65
        floor=Line([-4.6,-3.95,0],[-3.3,-3.95,0],color=INK,stroke_width=22)
        delta=DeltaCharacter().scale(.95); delta.move_to([-3.95,0,0]); delta.shift(UP*(-3.95+.12-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        def blink(m):
            t=self.renderer.time%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        delta.eyes.add_updater(blink)

        t=ValueTracker(T0); tilt=ValueTracker(0.)
        D=lambda: A+t.get_value()*(B-A)
        E=lambda: A+(t.get_value()+tilt.get_value())*(C-A)
        tri=Polygon(A,B,C,stroke_color=INK,stroke_width=12,fill_color=PAPER,fill_opacity=1)
        labsABC=VGroup(tex('A',58).next_to(A,UP,buff=.15),tex('B',58).next_to(B,DL,buff=.1),tex('C',58).next_to(C,DR,buff=.1))
        seg_op=ValueTracker(1.)
        def segs():
            o=seg_op.get_value()
            return VGroup(Line(A,D(),color=TEAL,stroke_width=13,stroke_opacity=o),Line(D(),B,color=CORAL,stroke_width=13,stroke_opacity=o),
                          Line(A,E(),color=TEAL,stroke_width=13,stroke_opacity=o),Line(E(),C,color=CORAL,stroke_width=13,stroke_opacity=o))
        sg=always_redraw(segs)
        def deline():
            d,e=D(),E(); u=unit(e-d)
            return VGroup(Line(d-u*.35,e+u*.35,color=INK,stroke_width=9),Dot(d,radius=.15,color=INK),Dot(e,radius=.15,color=INK),
                          tex('D',54).move_to(d+LEFT*.42),tex('E',54).move_to(e+RIGHT*.42))
        de=always_redraw(deline)
        par_op=ValueTracker(1.)
        def parmarks():
            g=VGroup(); o=par_op.get_value()
            if o<.01: return g
            for P,Q in ((D(),E()),(B,C)):
                m=(P+Q)/2; d=unit(Q-P); n=np.array([-d[1],d[0],0])
                g.add(VMobject(stroke_color=INK,stroke_width=6,stroke_opacity=o).set_points_as_corners([m-d*.18+n*.17,m,m-d*.18-n*.17]))
            return g
        pm=always_redraw(parmarks)

        # split bars: each side normalised to the same length; split points line up iff ratios match
        X0=-1.05; L=3.0; Y1=-2.65; Y2=-3.4
        bar_op=ValueTracker(1.)
        def bars():
            o=bar_op.get_value(); g=VGroup()
            if o<.01: return g
            fl=np.linalg.norm(D()-A)/np.linalg.norm(B-A); fr=np.linalg.norm(E()-A)/np.linalg.norm(C-A)
            rl=fl/(1-fl); rr=fr/(1-fr); ok=abs(rl-rr)<.005
            for y,f,lab,r in ((Y1,fl,r'AD{:}DB',rl),(Y2,fr,r'AE{:}EC',rr)):
                g.add(Rectangle(width=L*f,height=.46,stroke_width=0,fill_color=TEAL,fill_opacity=o).move_to([X0+L*f/2,y,0]))
                g.add(Rectangle(width=L*(1-f),height=.46,stroke_width=0,fill_color=CORAL,fill_opacity=o).move_to([X0+L*f+L*(1-f)/2,y,0]))
                g.add(tex(lab,54).set_opacity(o).move_to([X0-1.0,y,0]))
                g.add(tex(f'{r:.2f}',76,INK if ok else CORAL).set_opacity(o).move_to([X0+L+.85,y,0]))
            xs=X0+L*fl
            g.add(DashedLine([xs,Y1+.42,0],[xs,Y2-.42,0],color=INK,stroke_width=5,dash_length=.1).set_opacity(o))
            return g
        bg=always_redraw(bars)

        h0=fit(words('Two ratios.',116)).move_to([0,HY,0])
        self.add(floor,delta,tri,labsABC,sg,de,pm,bg,h0)

        # ---------------- HOOK: line sliding from frame 0 ----------------
        clock=ValueTracker(0.)
        drv=Mobject(); drv.add_updater(lambda m: t.set_value(hook_t(clock.get_value()))); self.add(drv)
        self.hit('whoosh',0.); self.hit('stamp',0.)
        def run_clock(t_end):
            d=max(.1,t_end-self.t); self.play(clock.animate(rate_func=linear).set_value(clock.get_value()+d),run_time=d)
        run_clock(cue('h1','Always')-.1)
        h1=fit(words('Always equal.',112,TEAL)).move_to([0,HY,0])
        self.play(swap(h0,h1,'scale'),clock.animate(rate_func=linear).set_value(clock.get_value()+.4),run_time=.4); self.hit('stamp')
        run_clock(cue('h2','parallel')-.1)
        self.hit('click')
        run_clock(cue('h2','always match')-.1)
        self.play(Circumscribe(bg,color=TEAL,buff=.15),clock.animate(rate_func=linear).set_value(clock.get_value()+.8),run_time=.8); self.hit('ding')
        run_clock(cue('l1')-.05)
        drv.clear_updaters(); self.remove(drv)

        # ---------------- LOCK-IN ----------------
        h2=fit(VGroup(words('the other',90),words('Thales theorem',96,TEAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.play(swap(h1,h2),t.animate.set_value(.58),run_time=.5); self.hit('swipe')
        self.at(cue('l1','I memorized')-.1)
        self.play(delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),run_time=.25)
        self.play(delta.arm_rest(),run_time=.25)
        h3=fit(VGroup(words('one',100),words('area trick',104,GOLD)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('l1','one area')-.1)
        self.play(swap(h2,h3,'scale'),run_time=.36); self.hit('stamp')

        # ---------------- BODY 1: same height → ratio of bases ----------------
        Dp,Ep=D(),E()
        self.at(cue('b1a'))
        self.play(bar_op.animate.set_value(0.),run_time=.3)
        cross=VGroup(DashedLine(B,Ep,color=INK,stroke_width=6,dash_length=.15),DashedLine(C,Dp,color=INK,stroke_width=6,dash_length=.15))
        self.play(LaggedStart(*[Create(c_) for c_ in cross],lag_ratio=.3),run_time=.6); self.hit('click')
        ADE=Polygon(A,Dp,Ep,stroke_width=0,fill_color=TEAL,fill_opacity=.4)
        BDE=Polygon(B,Dp,Ep,stroke_width=0,fill_color=CORAL,fill_opacity=.35)
        CDE=Polygon(C,Dp,Ep,stroke_width=0,fill_color=CORAL,fill_opacity=.35)
        F=foot(Ep,A,B); hE=DashedLine(Ep,F,color=GOLD,stroke_width=7,dash_length=.12)
        raE=RightAngle(Line(F,Ep),Line(F,A),length=.22,color=GOLD,stroke_width=5)
        sameh=fit(VGroup(words('same',96),words('height',104,GOLD)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('b1b','same height')-.15)
        self.play(FadeIn(ADE),FadeIn(BDE),swap(h3,sameh),run_time=.4); self.hit('pop')
        self.bring_to_front(sg,de)
        self.play(Create(hE),Create(raE),run_time=.4); self.hit('click')
        row1=tex(r'\triangle ADE:\triangle BDE\;=\;AD:DB',72); fit(row1,5.9).move_to([.65,-2.8,0])
        row1[0][0:4].set_color(TEAL); row1[0][5:9].set_color(CORAL)
        self.at(cue('b1b','left ratio')-.2)
        self.play(FadeIn(row1,shift=UP*.2),run_time=.4); self.hit('click')
        Fd=foot(Dp,A,C); hD=DashedLine(Dp,Fd,color=GOLD,stroke_width=7,dash_length=.12)
        raD=RightAngle(Line(Fd,Dp),Line(Fd,A),length=.22,color=GOLD,stroke_width=5)
        row2=tex(r'\triangle ADE:\triangle CDE\;=\;AE:EC',72); fit(row2,5.9).move_to([.65,-3.6,0])
        row2[0][0:4].set_color(TEAL); row2[0][5:9].set_color(CORAL)
        self.at(cue('b1c'))
        self.play(FadeOut(VGroup(BDE,hE,raE)),FadeIn(CDE),run_time=.35)
        self.bring_to_front(sg,de)
        self.play(Create(hD),Create(raD),run_time=.4); self.hit('click')
        self.at(cue('b1c','right ratio')-.2)
        self.play(FadeIn(row2,shift=UP*.2),run_time=.4); self.hit('click')

        # ---------------- REHOOK + BODY 2: equal areas (same base, between parallels) ----------------
        key=fit(VGroup(words('the key',96),words('move',104,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('r1'))
        self.play(swap(sameh,key,'scale'),FadeOut(VGroup(ADE,hD,raD)),FadeIn(BDE),run_time=.4); self.hit('stamp')
        self.bring_to_front(sg,de)
        base=Line(Dp,Ep,color=GOLD,stroke_width=16)
        self.at(cue('b2a','same base')-.1)
        self.play(Create(base),run_time=.4); self.hit('click')
        self.at(cue('b2a','parallel')-.1)
        bcl=Line(B,C,color=GOLD,stroke_width=10)
        self.play(Create(bcl),Flash(B+(C-B)/2,color=GOLD,line_length=.3,flash_radius=.5),run_time=.5); self.hit('pop')
        self.bring_to_front(de,pm)
        s=ValueTracker(0.)
        X=lambda: B+s.get_value()*(C-B)
        shear=always_redraw(lambda: Polygon(X(),Dp,Ep,stroke_color=CORAL,stroke_width=5,fill_color=CORAL,fill_opacity=.4))
        ar_ro=always_redraw(lambda: VGroup(words('area',54,INK),tex(f'={area(X(),Dp,Ep):.2f}',80,CORAL)).arrange(RIGHT,buff=.2).move_to([.65,-4.45,0]))
        self.at(cue('b2b','Slide')-.1)
        self.remove(BDE); self.add(shear); self.bring_to_front(base,de)
        self.play(FadeIn(ar_ro),run_time=.2)
        self.hit('whoosh')
        self.play(s.animate.set_value(1.),run_time=max(.8,cue('b2b','So they')-self.t-.1),rate_func=smooth)
        eq=fit(tex(r'\triangle BDE=\triangle CDE',100,CORAL)).move_to([0,HY,0])
        self.play(swap(key,eq,'scale'),run_time=.36); self.hit('stamp')
        self.play(s.animate.set_value(0.),run_time=.6,rate_func=smooth)
        final=fit(tex(r'AD:DB=AE:EC',110,TEAL)).move_to([0,HY,0])
        self.at(cue('b2c','have to')-.2)
        self.play(swap(eq,final),Circumscribe(VGroup(row1,row2),color=TEAL,buff=.15),run_time=.6); self.hit('ding')

        # ---------------- REHOOK 2 + honest limit: tilt ----------------
        catch=fit(VGroup(words('the',90),words('catch?',110,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('r2'))
        self.play(swap(final,catch,'scale'),FadeOut(VGroup(shear,ar_ro,base,bcl,cross,row1,row2,CDE)),bar_op.animate.set_value(1.),delta.surprised(),run_time=.4); self.hit('stamp')
        tilted=fit(VGroup(words('tilt it:',90),words('ratios split',96,CORAL)).arrange(DOWN,buff=.1)).move_to([0,HY,0])
        self.at(cue('b3','Tilt')-.1)
        self.hit('whoosh')
        self.play(tilt.animate.set_value(.17),par_op.animate.set_value(0.),run_time=.9,rate_func=smooth)
        self.play(swap(catch,tilted),run_time=.36); self.hit('stamp')
        self.at(cue('b3','split apart')+.3)
        self.play(tilt.animate.set_value(0.),par_op.animate.set_value(1.),delta.smile(),run_time=.6,rate_func=smooth); self.hit('click')

        # ---------------- CTA → loop back to frame 0 ----------------
        self.at(cue('cta'))
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),run_time=.2)
        self.play(delta.arm_rest(),run_time=.2)
        h0e=h0.copy()
        self.hit('whoosh')
        self.play(t.animate.set_value(hook_t(0)),Succession(FadeOut(tilted,run_time=.15),FadeIn(h0e,run_time=.25)),
                  run_time=max(.4,TOTAL-self.t-.02),rate_func=smooth)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
