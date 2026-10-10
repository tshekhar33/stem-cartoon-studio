"""'This triangle has three right angles' — 180° on paper vs 270° on a globe.

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py TriangleShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py TriangleShort

Geometry is exact:
* Globe: orthographic projection of the unit sphere; arcs are true great circles; the
  spherical angle at P between arcs to Q and R is the angle between the tangent vectors
  Q-(P.Q)P and R-(P.R)P.
* Paper: triangles are built from integer angles (50/60/70 and 20/25/135) so readouts are exact;
  torn corners move rigidly; the parallel-line proof rotates each wedge 180° about the
  midpoint of its side (the point reflection that maps an angle to its alternate angle).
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
BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'; PAPER='#FFFDF6'
GOLD='#D9A21B'  # darker yellow for yellow-coded text (contrast on off-white)
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
TOTAL=TL['duration']


def cue(lid,word=None,nth=1):
    l=LINES[lid]
    if word is None: return l['start']
    i=-1
    for _ in range(nth): i=l['text'].index(word,i+1)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def spring(t):
    return 1-np.exp(-6.5*t)*np.cos(10.5*t) if t<1 else 1.


def tex(s,size=72,color=INK):
    return MathTex(s,font_size=size,color=color)


def fit(m,w=8.2):
    if m.width>w: m.scale_to_fit_width(w)
    return m


# ---------------- sphere helpers ----------------
def sph(lat,lon):
    la,lo=np.radians(lat),np.radians(lon)
    return np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])


def slerp(p,q,t):
    om=np.arccos(np.clip(np.dot(p,q),-1,1))
    if om<1e-9: return p
    return (np.sin((1-t)*om)*p+np.sin(t*om)*q)/np.sin(om)


def sph_angle(P,Q,R):
    tq=Q-np.dot(P,Q)*P; tr=R-np.dot(P,R)*P
    return np.degrees(np.arccos(np.clip(np.dot(tq,tr)/np.linalg.norm(tq)/np.linalg.norm(tr),-1,1)))


class Globe:
    """Orthographic view: camera direction from (lat,lon) trackers; centre/radius trackers."""
    def __init__(self,center,radius,lat=22.,lon=45.):
        self.cx=ValueTracker(center[0]); self.cy=ValueTracker(center[1]); self.R=ValueTracker(radius)
        self.lat=ValueTracker(lat); self.lon=ValueTracker(lon)

    def basis(self):
        v=sph(self.lat.get_value(),self.lon.get_value())
        r=np.cross([0,0,1],v); r/=np.linalg.norm(r); u=np.cross(v,r)
        return v,r,u

    def proj(self,p,basis=None):
        v,r,u=basis or self.basis()
        return np.array([self.cx.get_value()+self.R.get_value()*np.dot(p,r),self.cy.get_value()+self.R.get_value()*np.dot(p,u),0.]),np.dot(p,v)

    def curve(self,pts,color,width,opacity=1.,back_opacity=0.):
        b=self.basis(); g=VGroup(); seg=[]; vis=None
        for p in pts:
            xy,d=self.proj(p,b); v=d>=0
            if vis is None: vis=v
            if v!=vis:
                if len(seg)>1: g.add(self._seg(seg,color,width,opacity if vis else back_opacity))
                seg=[seg[-1]] if seg else []; vis=v
            seg.append(xy)
        if len(seg)>1: g.add(self._seg(seg,color,width,opacity if vis else back_opacity))
        return g

    @staticmethod
    def _seg(pts,color,width,op):
        m=VMobject(stroke_color=color,stroke_width=width,stroke_opacity=op); m.set_points_as_corners(pts); return m

    def arc(self,p,q,color,width,n=60,**kw):
        return self.curve([slerp(p,q,t) for t in np.linspace(0,1,n)],color,width,**kw)

    def body(self):
        c=np.array([self.cx.get_value(),self.cy.get_value(),0]); R=self.R.get_value()
        disc=Circle(radius=R,stroke_color=INK,stroke_width=8,fill_color='#E3F2F0',fill_opacity=1).move_to(c)
        grid=VGroup()
        for lon in range(0,360,30):
            grid.add(self.curve([sph(la,lon) for la in np.linspace(-90,90,40)],TEAL,2.5,.35))
        for lat in (-60,-30,0,30,60):
            grid.add(self.curve([sph(lat,lo) for lo in np.linspace(0,360,73)],TEAL,2.5 if lat else 3.5,.35 if lat else .55))
        return VGroup(disc,grid)

    def corner(self,P,Q,R,eps,color):
        """Small right-angle-style corner mark at P between arcs to Q and R (on the sphere)."""
        a=slerp(P,Q,eps/np.arccos(np.dot(P,Q))); b=slerp(P,R,eps/np.arccos(np.dot(P,R)))
        m=a+b-P; m/=np.linalg.norm(m)
        return self.curve([a,m,b],color,7)


# ---------------- paper helpers ----------------
def tri_from_angles(A,base,alpha,beta):
    B=A+np.array([base,0,0]); gamma=180-alpha-beta
    ac=base*np.sin(np.radians(beta))/np.sin(np.radians(gamma))
    C=A+ac*np.array([np.cos(np.radians(alpha)),np.sin(np.radians(alpha)),0])
    return A,B,C


def unit(v): return v/np.linalg.norm(v)


def wedge(V,P1,P2,r,color,op=.9):
    """Filled angular sector at V between rays VP1, VP2 (interior angle), radius r."""
    a1=np.arctan2(*(P1-V)[1::-1]); a2=np.arctan2(*(P2-V)[1::-1])
    d=(a2-a1+PI)%(2*PI)-PI
    pts=[V]+[V+r*np.array([np.cos(a1+d*t),np.sin(a1+d*t),0]) for t in np.linspace(0,1,24)]
    return Polygon(*pts,stroke_color=INK,stroke_width=3,fill_color=color,fill_opacity=op)


def jag(P,Q,n=7,amp=.09,seed=0):
    rng=np.random.default_rng(seed); d=Q-P; nrm=np.array([-d[1],d[0],0])/np.linalg.norm(d)
    return [P+d*t+nrm*(amp*(1 if k%2 else -1)*rng.uniform(.5,1)) for k,t in enumerate(np.linspace(0,1,n))][1:-1]


def torn_pieces(A,B,C,d,colors,seed=1):
    """Corner pieces (one per vertex) and the remaining body, sharing jagged cut paths."""
    V=[A,B,C]; pieces=[]; cuts=[]
    for i in range(3):
        P=V[i]; Q=V[(i+1)%3]; R=V[(i+2)%3]
        a=P+unit(Q-P)*d; b=P+unit(R-P)*d
        path=[a]+jag(a,b,seed=seed+i)+[b]
        cuts.append(path)
        pieces.append(Polygon(P,*path,stroke_color=INK,stroke_width=3,fill_color=colors[i],fill_opacity=.95))
    body=Polygon(*reorder_body(cuts),stroke_color=INK,stroke_width=5,fill_color=PAPER,fill_opacity=1)
    return pieces,body


def reorder_body(cuts):
    # cuts[i] runs from (point on edge i->i+1) to (point on edge i->i-1). Walking the body
    # counter-clockwise: for vertex i we traverse its cut from the edge i-1 side to the edge i+1 side.
    pts=[]
    for i in range(3):
        pts+=cuts[i][::-1]
    return pts


def rigid(mob,pivot,angle,shift,rate=smooth):
    start=mob.copy()
    def upd(m,a):
        a=rate(a); m.become(start.copy().rotate(angle*a,about_point=pivot).shift(shift*a))
    return UpdateFromAlphaFunc(mob,upd)


def interior_start(V,P1,P2):
    """Direction angle (deg) of the ray from which the interior angle opens counter-clockwise."""
    a1=np.degrees(np.arctan2(*(P1-V)[1::-1])); a2=np.degrees(np.arctan2(*(P2-V)[1::-1]))
    return a1 if (a2-a1)%360<180 else a2


class TriangleShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        rings=VGroup(*[Circle(radius=r,color=TEAL,stroke_width=2,stroke_opacity=.07).move_to([0,1.2,0]) for r in (3.9,4.7,5.5)])
        floor=Line([-4.6,-3.65,0],[-2.5,-3.65,0],color=INK,stroke_width=26)
        delta=DeltaCharacter().scale(1.1); delta.move_to([-3.55,0,0]); delta.shift(UP*(-3.65+.14-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        def blink(m):
            t=self.renderer.time%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        delta.eyes.add_updater(blink)
        HY=5.6

        # ---------------- HOOK: the 270° globe triangle ----------------
        G=Globe([0,1.2],3.2,lat=22,lon=45-110)
        N=sph(90,0); E0=sph(0,0); E90=sph(0,90)
        globe=always_redraw(G.body)
        gtri=always_redraw(lambda: VGroup(G.arc(N,E0,CORAL,10),G.arc(E0,E90,CORAL,10),G.arc(E90,N,CORAL,10)))
        h0=tex(r'\text{3 right angles?}',96,INK).move_to([0,HY,0]); fit(h0)
        self.add(rings,floor,delta,globe,gtri,h0)
        self.hit('whoosh',0.)
        self.play(G.lon.animate.set_value(45),run_time=1.1,rate_func=spring)
        marks=[always_redraw(lambda P=P,Q=Q,R=R: G.corner(P,Q,R,.22,YELLOW)) for P,Q,R in ((E0,E90,N),(E90,N,E0),(N,E0,E90))]
        hl=VGroup(tex(r'90^\circ',96,INK),tex('+',96),tex(r'90^\circ',96,INK),tex('+',96),tex(r'90^\circ',96,INK),tex('=',96),tex(r'270^\circ',104,CORAL)).arrange(RIGHT,buff=.18).move_to([0,HY,0]); fit(hl)
        self.at(cue('h2')-.2)
        self.play(FadeOut(h0,shift=UP*.25),run_time=.18)
        for k,w in enumerate(('Ninety','Ninety','Ninety')):
            self.at(cue('h2',w,nth=k+1)-.05)
            self.play(Create(marks[k]),FadeIn(hl[2*k],scale=1.6),*( [FadeIn(hl[2*k-1])] if k else []),run_time=.25); self.hit('stamp')
        self.at(cue('h2','Two hundred')-.05)
        self.play(FadeIn(hl[5]),FadeIn(hl[6],scale=1.8),run_time=.3,rate_func=spring); self.hit('stamp')
        self.play(Indicate(hl[6],color=CORAL,scale_factor=1.15),delta.surprised(),run_time=.5)
        q=VGroup(tex(r'\text{textbook: }180^\circ',70,INK),tex('?',90,CORAL)).arrange(RIGHT,buff=.2).move_to([0,-4.35,0])
        self.at(cue('h3','every textbook')-.1)
        self.play(FadeIn(q,shift=UP*.2),run_time=.35); self.hit('pop')
        self.play(G.lon.animate.set_value(60),rate_func=there_and_back,run_time=1.0)

        # ---------------- LOCK-IN: globe parks in the corner, paper arrives ----------------
        self.at(cue('l1'))
        self.hit('whoosh')
        self.play(G.cx.animate.set_value(3.35),G.cy.animate.set_value(3.75),G.R.animate.set_value(.82),
                  FadeOut(VGroup(hl,q)),run_time=.6,rate_func=smooth)
        for m in marks: self.remove(m)
        A,B,C=tri_from_angles(np.array([-2.55,-1.25,0]),5.6,50,60)
        paper=Polygon(A,B,C,stroke_color=INK,stroke_width=5,fill_color=PAPER,fill_opacity=1)
        shadow=paper.copy().set_stroke(width=0).set_fill('#000000',.06).shift(DOWN*.12+RIGHT*.08)
        h2=VGroup(tex(r'\text{flat paper}',84,INK),tex(r'=180^\circ',96,TEAL)).arrange(RIGHT,buff=.25).move_to([0,HY,0]); fit(h2)
        paper.shift(DOWN*9); shadow.shift(DOWN*9)
        self.add(shadow,paper)
        self.play(paper.animate(rate_func=spring).shift(UP*9),shadow.animate(rate_func=spring).shift(UP*9),FadeIn(h2,shift=UP*.3),delta.smile(),run_time=.7); self.hit('pop')
        ten=VGroup(tex(r'10\text{ s}',80,GOLD)).move_to([2.4,-3.0,0])
        self.at(cue('l1','ten seconds')-.1)
        self.play(FadeIn(ten,scale=1.5),run_time=.3,rate_func=spring); self.hit('click')

        # ---------------- BODY 1: tear the corners ----------------
        cols=[TEAL,CORAL,YELLOW]
        names=[r'\alpha',r'\beta',r'\gamma']
        pieces,body=torn_pieces(A,B,C,1.05,cols,1)
        self.at(cue('b1a','Tear')-.05)
        self.add(body,*pieces); self.remove(paper,shadow)
        self.play(FadeOut(ten),*[p.animate.shift(unit(p.get_center()-paper.get_center())*.35) for p in pieces],run_time=.35); self.hit('tear')
        Q=np.array([.25,-3.15,0]); V=[A,B,C]; angs=[50,60,70]
        base=Line(Q+LEFT*3.0,Q+RIGHT*3.0,color=INK,stroke_width=6)
        # targets: beta in [0,60], gamma in [60,130], alpha in [130,180]
        tgt={1:0,2:60,0:130}
        self.at(cue('b1b','Line them')-.05)
        self.hit('whoosh')
        moves=[]
        for i in (1,2,0):
            P=V[i]; s0=interior_start(P,V[(i+1)%3],V[(i+2)%3])
            pivot=P+unit(pieces[i].get_center()-paper.get_center())*.35
            moves.append(rigid(pieces[i],pivot,np.radians(tgt[i]-s0),Q-pivot,rate_func_spring))
        self.play(LaggedStart(*moves,lag_ratio=.18),Create(base),run_time=1.3)
        self.hit('stamp')
        arc180=Arc(radius=1.35,start_angle=0,angle=PI,arc_center=Q,color=INK,stroke_width=5)
        r180=VGroup(tex(r'50^\circ',66,TEAL),tex('+',66),tex(r'60^\circ',66,CORAL),tex('+',66),tex(r'70^\circ',66,GOLD),tex('=',66),tex(r'180^\circ',72,INK)).arrange(RIGHT,buff=.14).move_to([0,-4.35,0]); fit(r180,8.0)
        self.at(cue('b1b','straight')-.1)
        self.play(Create(arc180),base.animate.set_color(TEAL),run_time=.4); self.hit('ding')
        self.at(cue('b1b','One eighty')-.15)
        self.play(FadeIn(r180,shift=UP*.2),run_time=.35)
        # skinny triangle, faster
        A2,B2,C2=tri_from_angles(np.array([-2.75,-.9,0]),6.0,20,25)
        self.at(cue('b1c')-.45)
        self.play(FadeOut(VGroup(body,*pieces,arc180,r180)),base.animate.set_color(INK),run_time=.25)
        thin=Polygon(A2,B2,C2,stroke_color=INK,stroke_width=5,fill_color=PAPER,fill_opacity=1)
        self.play(FadeIn(thin,shift=UP*.4),delta.arm_to(C2),run_time=.3); self.hit('swipe')
        p2,b2=torn_pieces(A2,B2,C2,.75,cols,5)
        self.add(b2,*p2); self.remove(thin)
        cen=(A2+B2+C2)/3
        self.play(*[p.animate.shift(unit(p.get_center()-cen)*.3) for p in p2],run_time=.25); self.hit('tear')
        V2=[A2,B2,C2]; tgt2={1:0,2:25,0:160}
        mv=[]
        for i in (1,2,0):
            P=V2[i]; s0=interior_start(P,V2[(i+1)%3],V2[(i+2)%3]); pivot=P+unit(p2[i].get_center()-cen)*.3
            mv.append(rigid(p2[i],pivot,np.radians(tgt2[i]-s0),Q-pivot,rate_func_spring))
        self.play(LaggedStart(*mv,lag_ratio=.15),delta.arm_rest(),run_time=.8); self.hit('stamp')
        r2=VGroup(tex(r'20^\circ',66,TEAL),tex('+',66),tex(r'25^\circ',66,CORAL),tex('+',66),tex(r'135^\circ',66,GOLD),tex('=',66),tex(r'180^\circ',72,INK)).arrange(RIGHT,buff=.14).move_to([0,-4.35,0]); fit(r2,8.0)
        self.at(cue('b1c','Same')-.1)
        arc2=arc180.copy()
        self.play(Create(arc2),FadeIn(r2,shift=UP*.2),base.animate.set_color(TEAL),run_time=.4); self.hit('ding')

        # ---------------- REHOOK 1 ----------------
        self.at(cue('r1'))
        why=VGroup(tex(r'\text{true}',84,TEAL),tex(r'\checkmark',84,TEAL),tex(r'\quad\text{why}',84,INK),tex('?',96,CORAL)).arrange(RIGHT,buff=.15).move_to([0,HY,0])
        self.play(FadeOut(h2,shift=UP*.3),FadeIn(why[:2],shift=UP*.3),run_time=.3); self.hit('swipe')
        self.at(cue('r1','Not why')-.05)
        self.play(FadeIn(why[2:],scale=1.4),delta.surprised(),run_time=.3,rate_func=spring); self.hit('stamp')

        # ---------------- BODY 2: parallel line + Z-angles ----------------
        self.at(cue('b2a')-.05)
        self.play(FadeOut(VGroup(b2,*p2,base,r2,arc2)),run_time=.3)
        tri=Polygon(A,B,C,stroke_color=INK,stroke_width=6,fill_color=PAPER,fill_opacity=1)
        W=[wedge(A,B,C,.95,TEAL),wedge(B,C,A,.95,CORAL),wedge(C,A,B,.95,YELLOW)]
        self.play(FadeIn(tri),*[FadeIn(w) for w in W],delta.smile(),run_time=.4); self.hit('pop')
        par=DashedLine(C+LEFT*4.6,C+RIGHT*4.0,color=INK,stroke_width=6,dash_length=.18)
        self.at(cue('b2a','parallel')-.15)
        self.play(Create(par),run_time=.6); self.hit('swipe')
        ab_ticks=VGroup(*[Triangle(color=INK,fill_opacity=1,stroke_width=0).scale(.09).rotate(-PI/2).move_to(X) for X in ((A+B)/2,C+RIGHT*1.6)])
        self.play(FadeIn(ab_ticks),run_time=.25)
        # alpha's alternate angle at C: rotate wedge 180° about midpoint of AC
        z1=VMobject(stroke_color=TEAL,stroke_width=10).set_points_as_corners([C+LEFT*2.2,C,A,A+RIGHT*2.2])
        z2=VMobject(stroke_color=CORAL,stroke_width=10).set_points_as_corners([C+RIGHT*2.2,C,B,B+LEFT*2.2])
        a_copy=W[0].copy(); b_copy=W[1].copy()
        self.at(cue('b2b','Each')-.05)
        self.play(Create(z1),run_time=.45); self.hit('click')
        self.play(Rotate(a_copy,PI,about_point=(A+C)/2),run_time=.8,rate_func=smooth); self.hit('pop')
        self.at(cue('b2b','Same Z')-.15)
        self.play(FadeOut(z1),Create(z2),run_time=.45); self.hit('click')
        self.play(Rotate(b_copy,PI,about_point=(B+C)/2),run_time=.8,rate_func=smooth); self.hit('pop')
        self.play(FadeOut(z2),run_time=.25)
        h3=VGroup(tex(r'\alpha',96,TEAL),tex('+',96),tex(r'\gamma',96,GOLD),tex('+',96),tex(r'\beta',96,CORAL),tex('=',96),tex(r'180^\circ',104,INK)).arrange(RIGHT,buff=.18).move_to([0,HY,0]); fit(h3)
        top_arc=Arc(radius=1.3,start_angle=0,angle=PI,arc_center=C,color=INK,stroke_width=6)
        self.at(cue('b2c','one straight')-.1)
        self.play(FadeOut(why,shift=UP*.3),FadeIn(h3,shift=UP*.3),Create(top_arc),par.animate.set_color(TEAL),run_time=.5); self.hit('ding')
        self.at(cue('b2c','every time')-.1)
        self.play(VGroup(W[2],a_copy,b_copy).animate.scale(1.12,about_point=C),rate_func=there_and_back,run_time=.5); self.hit('stamp')

        # ---------------- REHOOK 2 + BODY 3: back to the globe ----------------
        self.at(cue('r2'))
        self.hit('whoosh')
        self.play(FadeOut(VGroup(tri,*W,a_copy,b_copy,par,ab_ticks,top_arc)),FadeOut(h3,shift=UP*.3),run_time=.25)
        self.play(G.cx.animate.set_value(0),G.cy.animate.set_value(1.2),G.R.animate.set_value(3.2),delta.surprised(),run_time=.55,rate_func=smooth)
        h4=VGroup(tex(r'\text{no parallel lines}',84,CORAL)).move_to([0,HY,0]); fit(h4)
        # two meridians leave the equator at 90° (both "straight up") and still meet at the pole
        L1,L2=sph(0,15),sph(0,75)
        mt=ValueTracker(0.)
        mer=always_redraw(lambda: VGroup(G.arc(L1,slerp(L1,N,mt.get_value()),INK,9,n=40),G.arc(L2,slerp(L2,N,mt.get_value()),INK,9,n=40)))
        eqmarks=VGroup(always_redraw(lambda: G.corner(L1,N,sph(0,-30),.2,YELLOW)),always_redraw(lambda: G.corner(L2,N,sph(0,120),.2,YELLOW)))
        self.at(cue('b3a'))
        self.play(FadeOut(gtri),FadeIn(h4,shift=UP*.3),run_time=.3); self.hit('swipe')
        self.at(cue('b3a','both start')-.1)
        self.add(mer); self.play(FadeIn(eqmarks),run_time=.3); self.hit('click')
        self.riser(1.2)
        self.play(mt.animate.set_value(1.),run_time=max(.6,cue('b3a','crash')-self.t),rate_func=smooth)
        self.play(Flash(G.proj(N)[0],color=CORAL,line_length=.35,flash_radius=.5),run_time=.45); self.hit('stamp')
        # growing triangle: pole + two points at latitude lat, 90° apart; live exact angle sum
        lat=ValueTracker(82.)
        def tri_pts():
            a=sph(lat.get_value(),0); b=sph(lat.get_value(),90); return N,a,b
        def stri():
            P,Q2,R2=tri_pts(); return VGroup(G.arc(P,Q2,CORAL,10),G.arc(Q2,R2,CORAL,10),G.arc(R2,P,CORAL,10))
        def ssum():
            P,Q2,R2=tri_pts(); s=sph_angle(P,Q2,R2)+sph_angle(Q2,R2,P)+sph_angle(R2,P,Q2)
            return VGroup(tex(r'\text{sum}=',80,INK),tex(f'{s:.0f}^\\circ',96,CORAL if s>180.5 else INK)).arrange(RIGHT,buff=.2).move_to([0,-4.35,0])
        st=always_redraw(stri); ss=always_redraw(ssum)
        self.at(cue('b3b'))
        self.play(FadeOut(VGroup(mer,eqmarks)),run_time=.25)
        self.add(st,ss)
        self.at(cue('b3b','more')-.1)
        self.riser(2.4)
        self.play(lat.animate.set_value(0.),run_time=max(1.,cue('b3b','the more')+.5-self.t),rate_func=smooth); self.hit('ding')
        h5=VGroup(tex(r'90^\circ',96,INK),tex('+',96),tex(r'90^\circ',96,INK),tex('+',96),tex(r'90^\circ',96,INK),tex('=',96),tex(r'270^\circ',104,CORAL)).arrange(RIGHT,buff=.18).move_to([0,HY,0]); fit(h5)
        self.play(FadeOut(h4,shift=UP*.3),FadeIn(h5,shift=UP*.3),run_time=.35)

        # ---------------- CTA → loop back to frame 0 ----------------
        self.at(cue('cta'))
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),run_time=.2)
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.05),run_time=.15)
        self.play(delta.arm_rest(),delta.smile(),run_time=.2)
        self.at(cue('cta','Because')-.1)
        # restore the hook's start state (globe facing away, plain mouth) so the cut loops seamlessly
        self.add(gtri); self.remove(st)
        self.hit('whoosh')
        h0e=h0.copy(); ss.clear_updaters()
        self.play(Succession(FadeOut(VGroup(h5,ss),run_time=.25),FadeIn(h0e,run_time=.3)),G.lon.animate(rate_func=rush_into).set_value(45+250),run_time=max(.6,TOTAL-self.t-.02))
        G.lon.set_value(45-110)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def riser(self,d): self.sfx.append((self.t,f'riser:{d}'))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))


def rate_func_spring(t):
    return spring(t)
