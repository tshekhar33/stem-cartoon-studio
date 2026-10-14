"""BPT ('Thales theorem', NCERT Class 10) — v2, rebuilt on the Thales/triangle formula.

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py BPTShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py BPTShort

No letters, no ratio notation. Five equal steps on each side; parallel rungs land on matching
marks ('One. Two. Three. Four.' at measured word onsets). Proof: copies of the top triangle
tile the big triangle (up-tiles = translations, down-tiles = 180° rotations about a shared
edge's midpoint), so every row is equally tall and each side splits into equal steps; then
count 3:2 = 3:2. Between-marks case: refine to eighths, 5:3 = 5:3. Percent readouts are measured.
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
ONS=json.loads((HERE/'audio'/'word_onsets.json').read_text())['count_onsets']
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
def unit(v): return v/np.linalg.norm(v)
def swap(old,new):
    return Succession(FadeOut(old,shift=UP*.3,run_time=.14),FadeIn(new,shift=UP*.3,run_time=.22))


A=np.array([-1.25,4.4,0]); B=np.array([-2.85,-2.65,0]); C=np.array([3.85,-2.65,0])


def lat(i,j,n): return A+i*(B-A)/n+j*(C-B)/n
def ups(n): return [(i,j) for i in range(n) for j in range(i+1)]
def downs(n): return [(i,j) for i in range(1,n) for j in range(i)]


def up_tri(i,j,n,col=TEAL,op=.5):
    return Polygon(lat(i,j,n),lat(i+1,j,n),lat(i+1,j+1,n),stroke_color=INK,stroke_width=2,fill_color=col,fill_opacity=op)


def ticks(n,col_l=TEAL,col_r=CORAL,size=.24):
    g=VGroup()
    for P,col in ((B,col_l),(C,col_r)):
        d=unit(P-A); nrm=np.array([-d[1],d[0],0])
        for k in range(1,n):
            X=A+k/n*(P-A); g.add(Line(X-nrm*size,X+nrm*size,color=col,stroke_width=8))
    return g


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
        cen=(A+B+C)/3
        rings=VGroup(*[Polygon(*[cen+(v-cen)*k for v in (A,B,C)],stroke_color=TEAL,stroke_width=2,stroke_opacity=.07,fill_opacity=0) for k in (1.15,1.3)])
        tri=Polygon(A,B,C,stroke_color=INK,stroke_width=12,fill_color=PAPER,fill_opacity=1)
        left=Line(A,B,color=TEAL,stroke_width=14); right=Line(A,C,color=CORAL,stroke_width=14)
        h0=fit(head('Same marks?',112)).move_to([0,HY,0])
        self.add(rings,floor,delta,tri,h0)

        # ---------------- HOOK: short side, long side (motion on frame 0) ----------------
        tk5=ticks(5)
        self.hit('whoosh',0.)
        self.play(Create(left),LaggedStart(*[FadeIn(t_,scale=2) for t_ in tk5[:4]],lag_ratio=.25),run_time=.75)
        for k in range(4): self.hit('tick',.1+.17*k)
        self.at(cue('h1','long')-.15)
        self.play(Create(right),LaggedStart(*[FadeIn(t_,scale=2) for t_ in tk5[4:]],lag_ratio=.25),run_time=.75)
        for k in range(4): self.hit('tick',self.t-.65+.17*k)
        rungs=VGroup()
        for k,on in enumerate(ONS,start=1):
            f=k/5; r=Line(A+f*(B-A),A+f*(C-A),color=INK,stroke_width=8)
            start=Line(A,A+(C-A)*1e-3,color=INK,stroke_width=8)
            self.at(on-.3)
            self.add(start)
            self.play(Transform(start,r),run_time=.3,rate_func=rush_into)
            self.remove(start); self.add(r); rungs.add(r)
            self.hit('stamp')
            self.play(Flash(r.get_start(),color=YELLOW,line_length=.22,flash_radius=.35),
                      Flash(r.get_end(),color=YELLOW,line_length=.22,flash_radius=.35),run_time=.25)
        h1=fit(head('Same mark!',118,TEAL)).move_to([0,HY,0])
        nums=VGroup()
        for k in range(1,5):
            for P,col,sgn in ((B,TEAL,-1),(C,CORAL,1)):
                X=A+k/5*(P-A); nums.add(tex(str(k),52,col).move_to(X+np.array([sgn*.55,.1,0])))
        self.at(cue('h2','Every')-.05)
        self.play(swap(h0,h1),LaggedStart(*[FadeIn(n_,scale=1.5) for n_ in nums],lag_ratio=.08),run_time=1.0); self.hit('pop')

        # ---------------- slide: live percent on both sides ----------------
        f=ValueTracker(.4)
        def slider():
            ff=f.get_value(); D=A+ff*(B-A); E=A+ff*(C-A)
            pl=np.linalg.norm(D-A)/np.linalg.norm(B-A)*100; pr=np.linalg.norm(E-A)/np.linalg.norm(C-A)*100
            return VGroup(Line(D,E,color=GOLD,stroke_width=13),Dot(D,radius=.15,color=INK),Dot(E,radius=.15,color=INK),
                          tex(f'{pl:.0f}\\%',66,TEAL).next_to(D,LEFT,buff=.25),tex(f'{pr:.0f}\\%',66,CORAL).next_to(E,RIGHT,buff=.2))
        sl=always_redraw(slider)
        def headpct():
            ff=f.get_value()*100
            return fit(VGroup(tex(f'{ff:.0f}\\%',120,TEAL),tex('=',120),tex(f'{ff:.0f}\\%',120,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        hp=always_redraw(headpct)
        self.at(cue('h3'))
        self.play(FadeOut(nums),rungs.animate.set_stroke(opacity=.18),FadeOut(h1,shift=UP*.3),FadeIn(sl),run_time=.35)
        self.add(hp); self.hit('swipe')
        self.play(f.animate.set_value(.82),run_time=1.0,rate_func=smooth)
        self.play(f.animate.set_value(.25),run_time=1.0,rate_func=smooth)
        self.play(f.animate.set_value(.6),run_time=max(.5,cue('h3','Sixty')-self.t),rate_func=smooth); self.hit('stamp')
        self.play(Circumscribe(hp,color=GOLD,buff=.15),run_time=.8)

        # ---------------- LOCK-IN ----------------
        self.at(cue('l1'))
        self.remove(hp)
        h2=fit(VGroup(head('Class 10:',84),head("Thales' theorem",104,TEAL)).arrange(DOWN,buff=.12)).move_to([0,HY,0])
        self.play(FadeIn(h2,shift=UP*.3),FadeOut(sl),rungs.animate.set_stroke(opacity=1),run_time=.4); self.hit('swipe')
        self.at(cue('l1','never showed')-.1)
        self.play(delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),delta.surprised(),run_time=.25)
        self.play(delta.arm_rest(),run_time=.25)

        # ---------------- BODY 1: copies tile the triangle ----------------
        n=5
        top=up_tri(0,0,n,TEAL,.85)
        h3=fit(head('one tiny triangle',100)).move_to([0,HY,0])
        self.at(cue('b1a','tiny')-.1)
        self.play(swap(h2,h3),FadeIn(top,scale=1.3),run_time=.4); self.hit('pop')
        self.play(top.animate.scale(1.25),rate_func=there_and_back,run_time=.45)
        h4=fit(VGroup(head('slide copies',100),head('down',100,TEAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('b1b','Slide')-.1)
        copies=[top.copy().set_fill(opacity=.5) for _ in ups(n)]
        self.play(swap(h3,h4),run_time=.36); self.hit('swipe')
        self.play(LaggedStart(*[c.animate.shift(lat(i,j,n)-A) for c,(i,j) in zip(copies,ups(n))],lag_ratio=.07),run_time=1.3)
        for k in range(0,15,2): self.hit('tick',self.t-1.2+.08*k)
        flips=fit(head('flipped copies',110,GOLD)).move_to([0,HY,0])
        self.at(cue('b1b','gaps')-.1)
        self.play(swap(h4,flips),run_time=.36)
        dcop=[]
        for i,j in downs(n):
            u=up_tri(i,j,n,YELLOW,.6); piv=(lat(i,j,n)+lat(i+1,j+1,n))/2; dcop.append((u,piv))
        self.play(LaggedStart(*[Rotate(u,PI,about_point=piv) for u,piv in dcop],lag_ratio=.08),run_time=1.2)
        for k in range(0,10,2): self.hit('tick',self.t-1.1+.1*k)
        self.bring_to_front(rungs)
        perfect=fit(head('perfect tiling',108,TEAL)).move_to([0,HY,0])
        self.at(cue('b1b','perfectly')-.15)
        self.play(swap(flips,perfect),Flash(tri.get_center(),color=YELLOW,line_length=.4,flash_radius=1.8),run_time=.5); self.hit('stamp')
        allt=[*copies,*[u for u,_ in dcop]]
        allt.sort(key=lambda m_: -m_.get_center()[1])
        self.play(LaggedStart(*[m_.animate(rate_func=there_and_back).set_fill(opacity=.95) for m_ in allt],lag_ratio=.06),run_time=1.3)
        steps=fit(head('equal steps',108,GOLD)).move_to([0,HY,0])
        self.at(cue('b1c','equal steps')-.25)
        self.play(swap(perfect,steps),run_time=.36)
        lsteps=[Line(A+k/n*(B-A),A+(k+1)/n*(B-A),color=TEAL,stroke_width=20) for k in range(n)]
        rsteps=[Line(A+k/n*(C-A),A+(k+1)/n*(C-A),color=CORAL,stroke_width=20) for k in range(n)]
        self.play(LaggedStart(*[AnimationGroup(ShowPassingFlash(l_.copy(),time_width=.9),ShowPassingFlash(r_.copy(),time_width=.9)) for l_,r_ in zip(lsteps,rsteps)],lag_ratio=.3),run_time=1.4)
        for k in range(n): self.hit('click',self.t-1.3+.28*k)

        # ---------------- REHOOK: count ----------------
        tiles=VGroup(*copies,*[u for u,_ in dcop])
        cut=Line(A+.6*(B-A),A+.6*(C-A),color=GOLD,stroke_width=14)
        count=fit(head('now count',112)).move_to([0,HY,0])
        self.at(cue('r1'))
        self.play(swap(steps,count),tiles.animate.set_fill(opacity=.18),rungs.animate.set_stroke(opacity=.35),Create(cut),run_time=.4); self.hit('stamp')
        def cnt_labels(P,col,ks,sgn,size=56):
            g=VGroup()
            for idx,k in enumerate(ks):
                X=A+(k+.5)/n*(P-A); g.add(tex(str(idx+1),size,col).move_to(X+np.array([sgn*.6,0,0])))
            return g
        l3=cnt_labels(B,TEAL,[0,1,2],-1); r3=cnt_labels(C,CORAL,[0,1,2],1)
        l2=cnt_labels(B,INK,[3,4],-1); r2=cnt_labels(C,INK,[3,4],1)
        self.at(cue('b2a','Three')-.1)
        self.play(LaggedStart(*[FadeIn(m_,scale=1.6) for m_ in l3],lag_ratio=.3),*[ShowPassingFlash(s_.copy(),time_width=.9) for s_ in lsteps[:3]],run_time=.8)
        for k in range(3): self.hit('pop',self.t-.75+.24*k)
        self.at(cue('b2a','Three',nth=2)-.1)
        self.play(LaggedStart(*[FadeIn(m_,scale=1.6) for m_ in r3],lag_ratio=.3),*[ShowPassingFlash(s_.copy(),time_width=.9) for s_ in rsteps[:3]],run_time=.8)
        for k in range(3): self.hit('pop',self.t-.75+.24*k)
        self.at(cue('b2b','Two')-.1)
        self.play(LaggedStart(*[FadeIn(m_,scale=1.6) for m_ in (*l2,*r2)],lag_ratio=.15),run_time=.7); self.hit('click')
        res=fit(VGroup(tex('3:2',130,TEAL),tex('=',130),tex('3:2',130,CORAL)).arrange(RIGHT,buff=.35)).move_to([0,HY,0])
        self.at(cue('b2b','Three to')-.1)
        self.play(FadeOut(count,shift=UP*.3,run_time=.14),FadeIn(res[0],scale=1.4,run_time=.25)); self.hit('stamp')
        self.at(cue('b2b','three to')-.05)
        self.play(FadeIn(res[1:],scale=1.4),run_time=.3); self.hit('stamp')
        self.at(cue('b2b','whole theorem')-.1)
        self.play(Circumscribe(res,color=GOLD,buff=.15),delta.smile(),run_time=.7); self.hit('ding')

        # ---------------- REHOOK 2 + finer tiles ----------------
        btw=fit(head('between the marks?',100,CORAL)).move_to([0,HY,0])
        self.at(cue('r2'))
        self.play(FadeOut(res,shift=UP*.3,run_time=.14),FadeIn(btw,shift=UP*.3,run_time=.22),FadeOut(VGroup(l3,r3,l2,r2)),
                  cut.animate.put_start_and_end_on(A+.625*(B-A),A+.625*(C-A)),run_time=.5); self.hit('swipe')
        self.play(Indicate(cut,color=CORAL,scale_factor=1.04),run_time=.5)
        m=8
        tk8=ticks(m,size=.18)
        tiles8=VGroup(*[up_tri(i,j,m,TEAL,.45) for i,j in ups(m)],
                      *[Polygon(lat(i,j,m),lat(i,j+1,m),lat(i+1,j+1,m),stroke_color=INK,stroke_width=2,fill_color=YELLOW,fill_opacity=.5) for i,j in downs(m)])
        smaller=fit(head('smaller tiles',108,TEAL)).move_to([0,HY,0])
        self.at(cue('b3','smaller')-.15)
        self.play(swap(btw,smaller),FadeOut(VGroup(tiles,rungs,tk5,top)),run_time=.36)
        self.play(LaggedStart(*[FadeIn(t_,scale=.5) for t_ in tiles8],lag_ratio=.012),FadeIn(tk8),run_time=1.1)
        for k in range(8): self.hit('tick',self.t-1.0+.12*k)
        self.bring_to_front(cut)
        res8=fit(VGroup(tex('5:3',130,TEAL),tex('=',130),tex('5:3',130,CORAL)).arrange(RIGHT,buff=.35)).move_to([0,HY,0])
        self.at(cue('b3','line up')-.15)
        self.play(swap(smaller,res8),Flash(cut.get_start(),color=YELLOW,flash_radius=.4),Flash(cut.get_end(),color=YELLOW,flash_radius=.4),run_time=.5); self.hit('stamp')
        self.at(cue('b3','anywhere')-.1)
        self.play(Circumscribe(res8,color=GOLD,buff=.15),run_time=.6); self.hit('ding')

        # ---------------- CTA → loop back to frame 0 ----------------
        self.at(cue('cta'))
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),run_time=.2)
        self.play(delta.arm_rest(),run_time=.2)
        h0e=h0.copy()
        self.hit('whoosh')
        self.play(FadeOut(VGroup(tiles8,tk8,cut,left,right)),Succession(FadeOut(res8,run_time=.15),FadeIn(h0e,run_time=.25)),
                  run_time=max(.4,TOTAL-self.t-.02))
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
