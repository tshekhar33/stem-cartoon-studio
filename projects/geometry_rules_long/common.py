"""Shared timeline, style and helpers for the 16:9 long video (one Scene class per chapter).

Each chapter renders as its own clip whose length is the exact span between frame-quantised
chapter boundaries (audio/timeline.json). Inside a chapter, `self.at(t)` takes GLOBAL narration
time, so cues read the same as in the Shorts.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'src'))
from characters.delta import DeltaCharacter  # noqa: E402

config.frame_width=16; config.frame_height=9
BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'; GOLD='#D9A21B'; PAPER='#FFFDF6'
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
ONS=json.loads((HERE/'audio'/'word_onsets.json').read_text())
MFPS=60
def q(t): return round(t*MFPS)/MFPS
CHIDS=[c['id'] for c in TL['chapters']]
BOUND=[q(c['start']) for c in TL['chapters']]+[q(TL['lines'][-1]['end']+.95)]
END=BOUND[-1]
HY=3.62          # headline centre
HX=.8            # headline x (clear of the rule chip)
FLOOR_Y=-3.95
# LONGFORM_PLAYBOOK.md: long videos use their own tempo and sound, separate from the Shorts rules.
PROFILE='long'
MIN_RT=.6   # long-form: no text or object change faster than this


def cue(lid,word=None,nth=1):
    l=LINES[lid]
    if word is None: return l['start']
    i=-1
    for _ in range(nth): i=l['text'].index(word,i+1)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def on(lid,k): return ONS[lid][k]
def tex(s,size=72,color=INK): return MathTex(s,font_size=size,color=color)
def head(s,size=90,color=INK): return MathTex(r'\text{'+s+'}',font_size=size,color=color)
def fit(m,w=11.):
    if m.width>w: m.scale_to_fit_width(w)
    return m
def hl(*parts,buff=.28,w=11.,minor=False):
    """Headline. minor=True marks an echo of the narration: in long-form it never reaches the screen, the key
    headline before it simply stays up (Mayer's redundancy principle; LONGFORM_PLAYBOOK.md rule 4)."""
    g=fit(VGroup(*parts).arrange(RIGHT,buff=buff),w).move_to([HX,HY,0]); g.minor=minor; return g
def unit(v): return v/np.linalg.norm(v)
class Handoff(Animation):
    """A minor headline silently takes over the key headline on screen (same look), so later swaps and fades still work."""
    def __init__(self,old,new,**kw):
        self.old=old; super().__init__(new,**kw)
    def _setup_scene(self,scene):
        super()._setup_scene(scene)
        fam=set(self.old.get_family())
        parts=[m for m in scene.mobjects if m is self.old or (m.submobjects and set(m.get_family()[1:])<=fam)]   # itself, or the slices it entered in
        if parts:
            self.mobject.become(self.old.copy()); scene.remove(*parts); scene.add(self.mobject)
        else:  # the key headline is already gone: stay blank
            self.mobject.become(VGroup())
    def interpolate_mobject(self,alpha): pass


def swap(old,new,mode='shift'):
    if PROFILE=='long' and getattr(new,'minor',False): return Handoff(old,new)
    if PROFILE=='long':  # calm text change: fade out, then fade in in place (no pop, no scale burst)
        return Succession(FadeOut(old,run_time=.28),FadeIn(new,shift=UP*.12,run_time=.42))
    kw=dict(shift=UP*.3) if mode=='shift' else dict(scale=1.35)
    return Succession(FadeOut(old,shift=UP*.3,run_time=.14),FadeIn(new,run_time=.22,**kw))
def spring(t): return 1-np.exp(-6.5*t)*np.cos(10.5*t) if t<1 else 1.
def ang(P,A,B):
    a,b=unit(A-P),unit(B-P); return np.degrees(np.arccos(np.clip(np.dot(a,b),-1,1)))


def wedge(V,P1,P2,r,color,op=.88,stroke=3):
    a1=np.arctan2(*(P1-V)[1::-1]); a2=np.arctan2(*(P2-V)[1::-1])
    d=(a2-a1+PI)%(2*PI)-PI
    pts=[V]+[V+r*np.array([np.cos(a1+d*t),np.sin(a1+d*t),0]) for t in np.linspace(0,1,24)]
    return Polygon(*pts,stroke_color=INK,stroke_width=stroke,fill_color=color,fill_opacity=op)


def tick_mark(a,b,size=.2,width=7):
    m=(a+b)/2; d=unit(b-a); n=np.array([-d[1],d[0],0]); return Line(m-n*size,m+n*size,color=INK,stroke_width=width)


def bar_glyph(color,w=.55,h=.22):
    return Rectangle(width=w,height=h,stroke_width=0,fill_color=color,fill_opacity=1)


class Chapter(Scene):
    CH='open'; RULE=None

    def setup_chapter(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        i=CHIDS.index(self.CH) if self.CH in CHIDS else len(CHIDS)
        self.T0=BOUND[i]; self.T1=BOUND[i+1]
        self.clk=ValueTracker(self.T0)
        drv=Mobject(); drv.add_updater(lambda m,dt: self.clk.increment_value(dt)); self.add(drv)  # keeps waits live
        self.floor=Line([-7.75,FLOOR_Y,0],[-6.25,FLOOR_Y,0],color=INK,stroke_width=20)
        d=DeltaCharacter().scale(.82); d.move_to([-7.0,0,0]); d.shift(UP*(FLOOR_Y+.11-d.get_bottom()[1]))
        eyes_h=[e.height for e in d.eyes]
        def blink(m):
            t=self.clk.get_value()%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        d.eyes.add_updater(blink)
        self.delta=d
        self.add(self.floor,d)
        self.chip=None
        if self.RULE: self.chip=self.make_chip(self.RULE); self.add(self.chip)

    @staticmethod
    def make_chip(n,done=None):
        done=n-1 if done is None else done
        lab=head(f'Rule {n}',46) if n<=7 else head('7 rules',46)
        dots=VGroup(*[Circle(radius=.075,stroke_color=INK,stroke_width=2.5,
                             fill_color=(TEAL if k==n-1 else INK),fill_opacity=(1 if k<=done or k==n-1 else 0)) for k in range(7)]).arrange(RIGHT,buff=.09)
        g=VGroup(lab,dots).arrange(DOWN,buff=.12,aligned_edge=LEFT)
        return g.move_to([-7.55,3.95,0],aligned_edge=UL)

    @property
    def t(self): return self.renderer.time+self.T0
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))   # Shorts-style hit: muted in the long profile
    def reveal(self,k='chime',t=None): self.sfx.append((self.t if t is None else t,'R:'+k))   # a payoff: sounds in both profiles
    def play(self,*anims,fast=False,**kw):
        if PROFILE=='long':
            if anims and all(isinstance(a,Handoff) for a in anims): kw['run_time']=1/MFPS   # nothing changes on screen
            elif not fast and kw.get('run_time') is not None and kw['run_time']<MIN_RT: kw['run_time']=MIN_RT
            rt=kw.get('run_time')
            if rt is not None and self.t+rt>self.T1-1e-3: kw['run_time']=max(1/MFPS,self.T1-self.t)   # never run past the chapter end
        super().play(*anims,**kw)
    def riser(self,d,t=None): self.sfx.append((self.t if t is None else t,f'riser:{d}'))
    def at(self,t):
        dt=t-self.t
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
    def finish(self):
        self.at(self.T1)
        (HERE/'audio'/f'sfx_{self.CH}.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'start':self.T0,'end':self.t}))
    def wave(self,dy=.7,dx=.3):
        self.play(self.delta.arm_to(self.delta.get_top()+UP*dy+RIGHT*dx),run_time=.22)
        self.play(self.delta.arm_rest(),run_time=.22)


# ---------------- the circle rig (open, rule 1, rule 2) ----------------
class Rig:
    """Circle with chord ends A,B and point P, all angles in degrees; centre/radius trackers."""
    def __init__(s,cx=.9,cy=-1.0,R=2.7,a=180.,b=0.,p=125.):
        s.cx,s.cy,s.R=ValueTracker(cx),ValueTracker(cy),ValueTracker(R)
        s.a,s.b,s.p=ValueTracker(a),ValueTracker(b),ValueTracker(p)
        s.R0=2.7
        s.mark=ValueTracker(1.)   # angle mark + readout opacity
        s.leg=ValueTracker(1.)
    def O(s): return np.array([s.cx.get_value(),s.cy.get_value(),0])
    def pt(s,deg): return s.O()+s.R.get_value()*np.array([np.cos(np.radians(deg)),np.sin(np.radians(deg)),0])
    def A(s): return s.pt(s.a.get_value())
    def B(s): return s.pt(s.b.get_value())
    def P(s): return s.pt(s.p.get_value())
    def k(s): return s.R.get_value()/s.R0
    def angle(s): return ang(s.P(),s.A(),s.B())
    def base(s):
        k=s.k()
        return VGroup(Circle(radius=s.R.get_value(),color=INK,stroke_width=10*k).move_to(s.O()),
                      Line(s.A(),s.B(),color=INK,stroke_width=10*k),
                      Dot(s.A(),radius=.12*k,color=INK),Dot(s.B(),radius=.12*k,color=INK))
    def legs(s):
        k=s.k(); P=s.P(); o=s.leg.get_value()
        return VGroup(Line(P,s.A(),color=CORAL,stroke_width=9*k,stroke_opacity=o),Line(P,s.B(),color=CORAL,stroke_width=9*k,stroke_opacity=o),
                      Dot(P,radius=.15*k,color=CORAL,fill_opacity=o))
    def corner(s):
        k=s.k(); P=s.P(); A=s.A(); B=s.B(); o=s.mark.get_value(); a=s.angle()
        if abs(a-90)<.6:
            u,v=unit(A-P)*.42*k,unit(B-P)*.42*k
            m=VMobject(stroke_color=YELLOW,stroke_width=8*k,stroke_opacity=o,fill_color=YELLOW,fill_opacity=.35*o).set_points_as_corners([P+u,P+u+v,P+v,P,P+u])
        else:
            m=wedge(P,A,B,.55*k,YELLOW,.85*o,3*k*o)
        bis=unit(unit(A-P)+unit(B-P))
        r=tex(f'{a:.0f}^\\circ',int(62*max(k,.55)),INK).move_to(P-bis*.62*k+unit(P-s.O())*.5*k)
        r.set_opacity(o)
        return VGroup(m,r)
    def parts(s):
        return always_redraw(s.base),always_redraw(s.legs),always_redraw(s.corner)


# ---------------- mini icons for the 7-rule grid (open + finale) ----------------
TILE_W=3.0; TILE_H=2.55
TILE_C=[np.array([x,y,0]) for y in (.95,-2.0) for x in (-3.7,-.45,2.8,6.05)]


def tile_frame(i,num=True):
    c=TILE_C[i]
    r=RoundedRectangle(width=TILE_W,height=TILE_H,corner_radius=.18,stroke_color=INK,stroke_width=4,fill_color=PAPER,fill_opacity=1).move_to(c)
    g=VGroup(r)
    if num and i<7: g.add(tex(str(i+1),40,INK).move_to(c+np.array([-TILE_W/2+.28,TILE_H/2-.28,0])))
    return g


def icon(i,t,center=None,scale=1.):
    """Mini animated picture of rule i (0-based) at tile i (or `center`, scaled); t = clock (s)."""
    g=_icon(i,t)
    if center is not None or scale!=1.:
        g.scale(scale,about_point=TILE_C[i]).shift((TILE_C[i] if center is None else np.array(center))-TILE_C[i])
    return g


def _icon(i,t):
    c=TILE_C[i]+DOWN*.12
    def P2(x,y): return c+np.array([x,y,0])
    if i==0:  # Thales
        R=.85; O=c+DOWN*.05; th=np.radians(95+55*np.sin(1.3*t))
        A=O+LEFT*R; B=O+RIGHT*R; P=O+R*np.array([np.cos(th),np.sin(th),0]); u,v=unit(A-P)*.18,unit(B-P)*.18
        return VGroup(Circle(radius=R,color=INK,stroke_width=4).move_to(O),Line(A,B,color=INK,stroke_width=4),
                      Line(P,A,color=CORAL,stroke_width=4),Line(P,B,color=CORAL,stroke_width=4),
                      VMobject(stroke_color=YELLOW,stroke_width=4,fill_color=YELLOW,fill_opacity=.5).set_points_as_corners([P+u,P+u+v,P+v,P,P+u]))
    if i==1:  # inscribed angle
        R=.85; O=c+DOWN*.05
        pt=lambda d: O+R*np.array([np.cos(np.radians(d)),np.sin(np.radians(d)),0])
        A,B=pt(235),pt(305); g=VGroup(Circle(radius=R,color=INK,stroke_width=4).move_to(O),Line(A,B,color=TEAL,stroke_width=4))
        for ph in (0,3.0):
            P=pt(105+70*np.sin(.9*t+ph)); g.add(Line(P,A,color=INK,stroke_width=2.5),Line(P,B,color=INK,stroke_width=2.5),wedge(P,A,B,.22,CORAL,.9,1.5))
        return g
    if i==2:  # triangle 180
        A=P2(-1.05,-.7); B=P2(1.05,-.7); C=P2(-.6+1.0*np.sin(1.1*t),.75+.08*np.cos(1.7*t))
        return VGroup(Polygon(A,B,C,stroke_color=INK,stroke_width=4,fill_color=PAPER,fill_opacity=1),
                      wedge(A,B,C,.28,TEAL,.9,1.5),wedge(B,C,A,.28,CORAL,.9,1.5),wedge(C,A,B,.28,YELLOW,.9,1.5))
    if i==3:  # equal steps
        A=P2(-.45,.8); B=P2(-.75,-.75); C=P2(1.15,-.75); f=.5+.32*np.sin(1.2*t)
        return VGroup(Polygon(A,B,C,stroke_color=INK,stroke_width=4,fill_color=PAPER,fill_opacity=1),
                      Line(A,B,color=TEAL,stroke_width=5),Line(A,C,color=CORAL,stroke_width=5),
                      Line(A+f*(B-A),A+f*(C-A),color=GOLD,stroke_width=5))
    if i==4:  # Varignon
        base=[(-.95,.55),(.8,.8),(1.0,-.7),(-.6,-.6)]
        V=[P2(x+.22*np.sin(1.1*t+k*1.7),y+.2*np.cos(1.3*t+k*2.3)) for k,(x,y) in enumerate(base)]
        M=[(V[k]+V[(k+1)%4])/2 for k in range(4)]
        return VGroup(Polygon(*V,stroke_color=INK,stroke_width=4,fill_color=PAPER,fill_opacity=1),
                      Polygon(*M,stroke_color=TEAL,stroke_width=4,fill_color=YELLOW,fill_opacity=.45))
    if i==5:  # same area stack
        u=.26; p=.55+.5*np.sin(1.0*t); g=VGroup(); x0=-(6*u+p)/2
        for r in range(4):
            off=x0+p*(r+.5)/4
            for col in range(6):
                g.add(Square(u,stroke_color=INK,stroke_width=1.2,fill_color=(TEAL if (r+col)%2 else '#3DB7B4'),fill_opacity=.9).move_to(P2(off+(col+.5)*u,-.65+(r+.5)*u)))
        return g
    if i==6:  # Viviani
        s=1.9; h=s*np.sqrt(3)/2; V=[P2(-s/2,-.65),P2(s/2,-.65),P2(0,-.65+h)]
        P=(V[0]+V[1]+V[2])/3+np.array([.32*np.sin(1.2*t),.22*np.sin(2.1*t+.5),0])
        g=VGroup(Polygon(*V,stroke_color=INK,stroke_width=4,fill_color=PAPER,fill_opacity=1))
        for (a,b),col in zip(((V[0],V[1]),(V[1],V[2]),(V[2],V[0])),(TEAL,CORAL,GOLD)):
            d=unit(b-a); F=a+np.dot(P-a,d)*d; g.add(Line(P,F,color=col,stroke_width=4))
        return g.add(Dot(P,radius=.06,color=INK))
    return VGroup()
