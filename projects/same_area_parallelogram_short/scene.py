"""Same base, same parallels, same area (base × height; Thm 9.1 of the pre-2023 NCERT Class 9 book) — 'Same area. Same area. Same area.'

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py SameAreaShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py SameAreaShort

Built to RETENTION_PLAYBOOK.md (hook rules + BPT owner-review formula):
one big object, no letters, seen payoff (24 squares slide like a deck of cards), rhythmic stamps
at measured onsets (audio/word_onsets.json), one-move proof (cut the end triangle, slide it:
rectangle 6×4), serif MathTex headlines, honest limit (raise the top line: 30), loop.
Geometry: 6×4 unit squares (unit U). Row r slides by p·(r+½)/4 (staircase → parallelogram with
top shift p). Cut-and-slide is exact for 0 < p ≤ base.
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
ONS=json.loads((HERE/'audio'/'word_onsets.json').read_text())
TOTAL=TL['duration']


def cue(lid,word=None,nth=1):
    l=LINES[lid]
    if word is None: return l['start']
    i=-1
    for _ in range(nth): i=l['text'].index(word,i+1)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def tex(s,size=72,color=INK): return MathTex(s,font_size=size,color=color)
def head(s,size=100,color=INK): return MathTex(r'\text{'+s+'}',font_size=size,color=color)
def fit(m,w=8.3):
    if m.width>w: m.scale_to_fit_width(w)
    return m
def swap(old,new):
    return Succession(FadeOut(old,shift=UP*.3,run_time=.14),FadeIn(new,shift=UP*.3,run_time=.22))


U=.9; NC=6; NR=4; W=NC*U; H=NR*U
Y0=-1.5                      # base line
SHADES=[TEAL,'#3DB7B4']


class SameAreaShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        HY=5.6
        floor=Line([-4.6,-3.95,0],[-3.3,-3.95,0],color=INK,stroke_width=22)
        delta=DeltaCharacter().scale(.95); delta.move_to([-3.95,0,0]); delta.shift(UP*(-3.95+.12-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        def blink(m):
            t=self.renderer.time%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        delta.eyes.add_updater(blink)

        p=ValueTracker(0.)      # top shift
        nr=ValueTracker(NR)     # rows (honest-limit beat raises the top line)
        gop=ValueTracker(1.)    # grid opacity (always_redraw ignores FadeOut)
        def x0(): return -(W+p.get_value())/2   # keep the shape centred
        def rows():
            g=VGroup(); pp=p.get_value(); k=int(round(nr.get_value())); o=gop.get_value()
            # never return an empty group: become() keeps stale squares; fade via opacity instead
            for r in range(k):
                off=x0()+pp*(r+.5)/NR
                for c in range(NC):
                    g.add(Square(U,stroke_color=INK,stroke_width=2.5,stroke_opacity=o,fill_color=SHADES[(r+c)%2],fill_opacity=.85*o).move_to([off+(c+.5)*U,Y0+(r+.5)*U,0]))
            return g
        grid=always_redraw(rows)
        top_y=lambda: Y0+nr.get_value()*U
        par=always_redraw(lambda: VGroup(DashedLine([-4.5,Y0,0],[4.5,Y0,0],color=INK,stroke_width=6,dash_length=.2,stroke_opacity=.55),
                                          DashedLine([-4.5,top_y(),0],[4.5,top_y(),0],color=INK,stroke_width=6,dash_length=.2,stroke_opacity=.55)))
        h0=fit(head('Same area?',92)).move_to([0,6.55,0])
        self.add(floor,delta,par,grid,h0)

        # ---------------- HOOK: 'Same area.' x3 — push the stack, stamp 24 ----------------
        stamps=[tex('24',150,TEAL),tex('=',150),tex('24',150,TEAL),tex('=',150),tex('24',150,TEAL)]
        hl=fit(VGroup(*stamps).arrange(RIGHT,buff=.3)).move_to([0,HY-.35,0])
        targets=[1.1,2.2,3.0]
        self.hit('whoosh',0.)
        for k,(on,pt_) in enumerate(zip(ONS['h1'],targets)):
            self.at(max(0.,on-.02))
            anims=[p.animate(rate_func=rush_from).set_value(pt_),FadeIn(hl[2*k],scale=1.3)]
            if k: anims.append(FadeIn(hl[2*k-1]))
            self.play(*anims,run_time=.42); self.hit('stamp')
        # 'It leans more every time': one more push
        self.at(ONS['h2'][0]-.02)
        self.hit('whoosh')
        self.play(p.animate(rate_func=rush_from).set_value(3.6),run_time=.6)
        # 'but it's still exactly twenty-four squares': ripple count across every square, stamp on 'twenty-four'
        self.at(ONS['h2'][1]-.05)
        sq=rows(); gop.set_value(0.); self.add(sq)
        order=sorted(range(len(sq)),key=lambda i: (sq[i].get_center()[1],sq[i].get_center()[0]))
        tf=fit(VGroup(tex('24',150,TEAL),head('squares',110)).arrange(RIGHT,buff=.35)).move_to([0,HY,0])
        t0=self.t; lag=ONS['h2'][2]-t0-.14
        self.play(LaggedStart(*[sq[i].animate(rate_func=there_and_back).set_fill(YELLOW,opacity=1) for i in order],lag_ratio=.05,run_time=1.6),
                  Succession(Wait(lag),FadeOut(VGroup(hl,h0),shift=UP*.3,run_time=.14),FadeIn(tf,scale=1.3,run_time=.22)))
        for k in range(0,24,3): self.hit('tick',t0+.1+.065*k)
        self.hit('pop',t0+lag+.14)
        # LaggedStart leaves its own Group of the ripple squares in the scene: drop it with sq
        self.remove(sq,*[m for m in self.mobjects if type(m) is Group]); gop.set_value(1.)
        grid.update()  # a static wait freezes the last drawn frame: redraw now or the stack stays invisible

        # ---------------- 'Same base. Same height.' stamps ----------------
        bx=lambda: x0()+p.get_value()/(2*NR)   # under the bottom row
        base=always_redraw(lambda: Line([bx(),Y0,0],[bx()+W,Y0,0],color=GOLD,stroke_width=16))
        hx=lambda: x0()+W+p.get_value()+.45
        hgt=always_redraw(lambda: DoubleArrow([hx(),Y0,0],[hx(),top_y(),0],buff=0,color=CORAL,stroke_width=10,tip_length=.28))
        b_h=fit(VGroup(head('same base',96,GOLD),head('same height',96,CORAL)).arrange(DOWN,buff=.15)).move_to([0,HY,0])
        self.at(ONS['h3'][0]-.05)
        self.play(Create(base),Succession(FadeOut(tf,shift=UP*.3,run_time=.14),FadeIn(b_h[0],shift=UP*.3,run_time=.22)),run_time=.36); self.hit('stamp')
        self.at(ONS['h3'][1]-.05)
        self.play(GrowFromCenter(hgt),FadeIn(b_h[1],shift=UP*.3),run_time=.36); self.hit('stamp')
        self.at(ONS['h3'][2]-.05)
        self.hit('whoosh')
        self.play(p.animate.set_value(.4),run_time=.7,rate_func=smooth)
        self.play(p.animate.set_value(2.6),run_time=.9,rate_func=smooth); self.hit('click')

        # ---------------- LOCK-IN ----------------
        # 'Every math book says base times height.' (the current NCERT Class 9 book dropped the Areas chapter)
        bxh=MathTex(r'\text{base}',r'\times',r'\text{height}',font_size=120)
        for m,c in zip(bxh,[GOLD,INK,CORAL]): m.set_color(c)
        lk=fit(VGroup(head('every book says',84),bxh).arrange(DOWN,buff=.12)).move_to([0,HY,0])
        self.at(cue('l1'))
        self.play(Succession(FadeOut(b_h,shift=UP*.3,run_time=.14),FadeIn(lk[0],shift=UP*.3,run_time=.22)),p.animate(run_time=.5).set_value(2.2)); self.hit('swipe')
        self.at(ONS['l1'][2]-.05)   # 'base'
        self.play(FadeIn(bxh[0],scale=1.3),Flash([bx()+W/2,Y0,0],color=GOLD,line_length=.3,flash_radius=.9),run_time=.3); self.hit('stamp')
        self.at(cue('l1')+1.63-.05)   # 'height' (energy dip, see tools/word_onsets.py)
        self.play(FadeIn(bxh[1:],scale=1.3),Flash([hx(),(Y0+top_y())/2,0],color=CORAL,line_length=.3,flash_radius=.9),run_time=.3); self.hit('stamp')
        self.at(ONS['l1'][3]-.1)
        self.play(delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),delta.surprised(),run_time=.25)
        self.play(delta.arm_rest(),run_time=.25)

        # ---------------- BODY: smooth → cut → slide → rectangle ----------------
        P=p.get_value(); X0=x0()
        BL=np.array([X0,Y0,0]); BR=BL+RIGHT*W; TR=BR+np.array([P,H,0]); TLp=BL+np.array([P,H,0])
        para=Polygon(BL,BR,TR,TLp,stroke_color=INK,stroke_width=10,fill_color=TEAL,fill_opacity=.85)
        sm=fit(head('smooth it out',110)).move_to([0,HY,0])
        self.at(cue('b1a','Smooth')-.1)
        self.play(swap(lk,sm),run_time=.36)
        self.play(FadeIn(para),gop.animate.set_value(0.),FadeOut(VGroup(base,hgt)),run_time=.6); self.hit('swipe')
        pg=fit(head('parallelogram',110,TEAL)).move_to([0,HY,0])
        self.at(cue('b1a')+2.067-.1)  # 'parallelogram' (energy dip, see tools/word_onsets.py)
        self.play(swap(sm,pg),para.animate(rate_func=there_and_back).scale(1.05),run_time=.4); self.hit('pop')
        cutline=DashedLine(TLp,np.array([TLp[0],Y0,0]),color=INK,stroke_width=8,dash_length=.18)
        tri=Polygon(BL,np.array([TLp[0],Y0,0]),TLp,stroke_color=INK,stroke_width=6,fill_color=CORAL,fill_opacity=.95)
        rest=Polygon(np.array([TLp[0],Y0,0]),BR,TR,TLp,stroke_color=INK,stroke_width=10,fill_color=TEAL,fill_opacity=.85)
        cut=fit(head('one cut',118,CORAL)).move_to([0,HY,0])
        self.at(cue('b1b','Cut')-.1)
        self.play(swap(pg,cut),Create(cutline),run_time=.5); self.hit('click')
        self.remove(para); self.add(rest,tri,cutline)
        self.play(tri.animate.shift(DOWN*.15+LEFT*.15),run_time=.25); self.hit('tear')
        slide=fit(head('slide it',118,CORAL)).move_to([0,HY,0])
        self.at(cue('b1c','Slide')-.1)
        self.hit('whoosh')
        self.play(swap(cut,slide),tri.animate.shift(RIGHT*W+UP*.15+RIGHT*.15),FadeOut(cutline),run_time=.9,rate_func=smooth); self.hit('stamp')
        self.at(cue('b1c','fits')-.1)
        self.play(Flash(BR+np.array([P/2,H/2,0]),color=YELLOW,line_length=.35,flash_radius=1.0),tri.animate.set_fill(TEAL,opacity=.85),run_time=.5); self.hit('ding')
        rect=Polygon(np.array([TLp[0],Y0,0]),np.array([TLp[0]+W,Y0,0]),TR,TLp,stroke_color=INK,stroke_width=10,fill_color=TEAL,fill_opacity=.85)
        self.remove(rest,tri); self.add(rect)
        # 6 x 4 = 24
        rg=VGroup(*[Line([TLp[0]+c*U,Y0,0],[TLp[0]+c*U,Y0+H,0],color=INK,stroke_width=2.5) for c in range(1,NC)],
                  *[Line([TLp[0],Y0+r*U,0],[TLp[0]+W,Y0+r*U,0],color=INK,stroke_width=2.5) for r in range(1,NR)])
        res=fit(VGroup(tex('6',150,GOLD),tex(r'\times',150),tex('4',150,CORAL),tex('=',150),tex('24',150,TEAL)).arrange(RIGHT,buff=.25)).move_to([0,HY,0])
        bl2=Line([TLp[0],Y0,0],[TLp[0]+W,Y0,0],color=GOLD,stroke_width=16)
        hg2=DoubleArrow([TLp[0]+W+.45,Y0,0],[TLp[0]+W+.45,Y0+H,0],buff=0,color=CORAL,stroke_width=10,tip_length=.28)
        rc=fit(head('rectangle',118,TEAL)).move_to([0,HY,0])
        self.at(ONS['b1d'][1]-.05)
        self.play(swap(slide,rc),Create(rg),run_time=.45); self.hit('pop')
        self.at(ONS['b1d'][2]-.05)
        self.play(Succession(FadeOut(rc,shift=UP*.3,run_time=.14),FadeIn(res[0],scale=1.3,run_time=.22)),Create(bl2),run_time=.4); self.hit('stamp')
        self.at(ONS['b1d'][3]-.05)
        self.play(FadeIn(res[1:3],scale=1.3),GrowFromCenter(hg2),run_time=.35); self.hit('stamp')
        self.at(ONS['b1d'][4]-.05)
        self.play(FadeIn(res[3:],scale=1.3),delta.smile(),run_time=.35); self.hit('ding')

        # ---------------- REHOOK + honest limit: lift the top line ----------------
        ct=fit(head('the catch?',118,CORAL)).move_to([0,HY,0])
        self.at(cue('r1'))
        self.play(swap(res,ct),FadeOut(VGroup(rect,rg,bl2,hg2)),run_time=.4); self.hit('stamp')
        p.set_value(1.6)
        self.play(gop.animate.set_value(1.),run_time=.3)
        hgt2=always_redraw(lambda: DoubleArrow([hx(),Y0,0],[hx(),top_y(),0],buff=0,color=CORAL,stroke_width=10,tip_length=.28))
        self.add(hgt2)
        lift=fit(VGroup(tex('30',150,CORAL),tex(r'\neq',150),tex('24',150,TEAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(ONS['b2'][0]-.05)
        self.hit('whoosh')
        self.play(nr.animate.set_value(5),run_time=.8,rate_func=smooth)
        self.play(Succession(FadeOut(ct,shift=UP*.3,run_time=.14),FadeIn(lift[0],scale=1.3,run_time=.22))); self.hit('stamp')
        self.at(cue('b2')+1.634-.05)  # 'grows' (energy dip, see tools/word_onsets.py)
        self.play(FadeIn(lift[1:],scale=1.3),run_time=.3); self.hit('stamp')
        sec=fit(VGroup(head('height',110,CORAL),head('is the secret',96)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(ONS['b2'][2]-.1)
        self.play(swap(lift,sec),nr.animate.set_value(4),run_time=.6); self.hit('click')

        # ---------------- CTA → loop back to frame 0 ----------------
        self.at(cue('cta'))
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),run_time=.2)
        self.play(delta.arm_rest(),run_time=.2)
        h0e=h0.copy()  # frame-0 top line
        self.hit('whoosh')
        self.play(p.animate.set_value(0.),FadeOut(hgt2),Succession(FadeOut(sec,run_time=.15),FadeIn(h0e,run_time=.25)),
                  run_time=max(.4,TOTAL-self.t-.02),rate_func=smooth)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
