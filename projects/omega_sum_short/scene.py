"""Complex Numbers Are Geometry, episode 1: Why the Cube Roots of 1 Add Up to 0 (2026-10-24).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py OmegaSum
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py OmegaSum

The dial: the complex plane with the unit circle; the three cube roots of 1 are blue arrows (1, ω, ω²).
  Hook (0-3.6 s): the claim on frame 0 ("each one cubed = 1 / sum = 0"); the arrows slide tip to tail and close.
  Lock (3.6-6.9 s): "the 3 cube roots of 1: how do they cancel?"; tags 1³ = ω³ = (ω²)³ = 1.
  B-roll (6.9-8.9 s): hard cut to a three-way tug of war (equal pulls 120° apart); cut back as the knot "never moves".
  Build (10-17 s): multiplying by ω turns an arrow a third of a turn (red arc); three thirds bring it home: ω³ = 1.
  Rehook (17.4-24.7 s, 49 %): "Do the four fourth roots of 1 cancel too?" yes/no guess; a square closes, then a pentagon.
  Aha (25-33.4 s): turn the whole picture one step: the arrows only swap places, so the total stays put; but a turn
  moves every point except the centre (test dots sweep away, the centre stays), so the total is 0.
  Payoff and loop: the triangle closes, "1 + ω + ω² = 0" (exam line); the arrows return to frame 0.
Design rules: SHORTS_PLAYBOOK_V2.md (midnight, Lexend on a shared baseline, safe zone, Delta at hook and payoff only).
ω is set in Commissioner Bold (OFL; Lexend has no Greek), via t2f.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'src'))
from shorts_style import PALETTES, CX, SAFE_L, SAFE_R, fit_safe, delta_dark  # noqa: E402

config.frame_height=16; config.frame_width=9
PAL=PALETTES['midnight']
INK,MUTE,BG=PAL['ink'],PAL['mute'],PAL['bg']
BLUE,YEL,TEAL,RED='#58C4DD','#F9D65C','#5CD0B3','#FC6255'
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
ONS=json.loads((HERE/'audio'/'word_onsets.json').read_text())
TOTAL=TL['duration']+.3
BG_IMG=ROOT/'assets'/'backgrounds'/'midnight_vignette_1080x1920.png'

# ---------------- word cues (s): audio/word_onsets.json (voiced segments) and audio/word_times.json ----------------
W=dict(together=ONS['h1'][1], zero_h=ONS['h1'][3], they=ONS['l1'][0], cube=4.30, how=ONS['l1'][2],
       like=ONS['b1'][0], never=ONS['b1'][3], mult=ONS['c1'][0], turns=ONS['c1'][2], third=ONS['c1'][3],
       three=ONS['c2'][0], home=14.89, cubed=16.20, guess=ONS['r1'][0], four=ONS['r1'][2], roots=19.0,
       yes=ONS['r2'][0], equal=ONS['r2'][1], why=ONS['r2'][3], turn=ONS['p1'][0], swap=27.33, total=28.42,
       stays=28.84, but=ONS['p2'][0], every=30.74, center=31.85, so=32.27, zero=33.40, follow=ONS['cta'][0])

# ---------------- layout (safe box: x -4.05 ... 3.24, y -4.0 ... 6.4) ----------------
KICK_Y,BIG_Y,CAP_Y=6.1,4.98,-2.75
D=np.array([CX,1.35,0]); U=2.1             # the dial: centre and unit length


def unit(v): return v/np.linalg.norm(v)
def ang(a): return np.array([np.cos(a),np.sin(a),0])
def rot(v,a): return np.array([v[0]*np.cos(a)-v[1]*np.sin(a),v[0]*np.sin(a)+v[1]*np.cos(a),0])
def glow(m,color,w,op=1.):
    """Neon stroke: three soft halos under a crisp core (op scales every layer)."""
    return VGroup(*[m.copy().set_stroke(color,w*k,a*op) for k,a in ((6.,.05),(3.6,.10),(2.1,.22),(1.,1.))])
def gdot(p,color,r=.13,op=1.):
    return VGroup(*[Dot(p,radius=r*s,color=color,fill_opacity=o*op) for s,o in ((3.6,.05),(2.4,.10),(1.6,.24),(1.,1.))])
def nil():
    """An invisible placeholder. An always_redraw group that turns empty leaves a white dot at the origin (Manim CE 0.21),
    so a hidden rig returns this instead."""
    return VGroup(Dot(D,radius=.001,fill_opacity=0,stroke_opacity=0))
def arrow(p,q,color,op=1.,w=7,tip=.24):
    d=unit(q-p); t=Triangle(fill_color=color,fill_opacity=op,stroke_width=0).scale(tip).rotate(np.arctan2(d[1],d[0])-PI/2)
    t.move_to(q-d*tip)                     # circumradius = tip: the tip vertex lands on q
    return VGroup(glow(Line(p,q-d*tip*1.2),color,w,op),t)


def T(s,size,color=INK,weight=BOLD):
    return fit_safe(Text(s,font='Lexend',weight=weight,font_size=size,color=color,t2f={'ω':'Commissioner'}))
DESC=set('gjpqy,;()'); FLOAT=set('=+-−×'); SUPER=set('²³')
def _metrics(t,s):
    ch=[c for c in s if not c.isspace()]
    if len(ch)!=len(t.submobjects): return t.get_bottom()[1],None
    base=[g.get_bottom()[1] for c,g in zip(ch,t) if c not in DESC|FLOAT|SUPER]
    xh=[g.height for c,g in zip(ch,t) if c in 'acemnorsuvwxzω']
    return (float(np.median(base)) if base else None),(float(np.median(xh)) if xh else None)
def row(*parts,y):
    """One line of type on a shared baseline: a word space between parts, a thin space around '='; '=' sits at the
    middle of the x-height."""
    ts=[T(s,sz,c) for s,sz,c in parts]
    g=VGroup(*ts)
    for k in range(1,len(ts)):
        a,b=parts[k-1],parts[k]
        gap=.28 if FLOAT&{a[0].strip(),b[0].strip()} else .005*min(a[1],b[1])
        ts[k].next_to(ts[k-1],RIGHT,buff=gap)
    m=[_metrics(t,s) for t,(s,_,_) in zip(ts,parts)]
    xh=max([x for _,x in m if x] or [.5])
    for t,(b,_),(s,_,_) in zip(ts,m,parts):
        if s.strip() in FLOAT: t.move_to([t.get_x(),xh*.5,0])
        elif b is not None: t.shift(DOWN*b)
    return fit_safe(g).move_to([CX,y,0])
def head(kick,*big):
    """Two-line headline: a small kicker over a big line. The kicker's top stays 0.18 under the top safe edge (room for the
    swap's upward exit), and the big line sits at least 0.12 under the kicker."""
    k=row((kick,54,MUTE),y=KICK_Y); g=row(*big,y=BIG_Y)
    if k.get_top()[1]>6.22: k.shift(DOWN*(k.get_top()[1]-6.22))
    if g.get_top()[1]>k.get_bottom()[1]-.12: g.shift(DOWN*(g.get_top()[1]-k.get_bottom()[1]+.12))
    return VGroup(k,g)
def swap(old,new):
    return Succession(FadeOut(old,shift=UP*.1,run_time=.16),FadeIn(new,shift=UP*.18,run_time=.26))


def roots_rig(n,labels,ch,rt,op,dims=None,lab_op=None,color=BLUE,u=U):
    """n arrows from the dial centre at the n-th roots of 1 (turned by rt). ch=0: a star; ch=1: tip to tail."""
    labs=[T(s,64,INK) if s else None for s in labels]
    def f():
        o=op.get_value(); g=VGroup()
        if o<.01: return nil()
        c=ch.get_value(); r=rt.get_value(); tail=D.copy()
        vs=[u*ang(TAU*k/n+r) for k in range(n)]
        for k,v in enumerate(vs):
            t0=D+c*(tail-D); dk=dims[k].get_value() if dims else 1.
            g.add(arrow(t0,t0+v,color,o*dk))
            if labs[k] is not None and (lab_op is None or lab_op.get_value()>.01):
                star=D+v*1.24; mid=tail+v/2+unit(rot(v,-PI/2))*.45
                lo=o*dk*(lab_op.get_value() if lab_op else 1.)
                g.add(labs[k].copy().set_opacity(lo).move_to((1-c)*star+c*mid))
            tail=tail+v
        return g
    return always_redraw(f)


class OmegaSum(Scene):
    def construct(self):
        self.sfx=[]; self.drift=[]
        bg=ImageMobject(str(BG_IMG)).scale_to_fit_height(16).move_to(ORIGIN); bg.set_z_index(-100); self.add(bg)
        clk=ValueTracker(0.)
        drv=Mobject(); drv.add_updater(lambda m,dt: clk.set_value(self.renderer.time)); self.add(drv)   # frame clock

        dial=VGroup(DashedLine(D+LEFT*(U+.5),D+RIGHT*(U+.5),color=MUTE,stroke_width=2,dash_length=.1,stroke_opacity=.35),
                    DashedLine(D+DOWN*(U+.5),D+UP*(U+.5),color=MUTE,stroke_width=2,dash_length=.1,stroke_opacity=.35),
                    Circle(radius=U,color=MUTE,stroke_width=2.5,stroke_opacity=.35).move_to(D))
        ch3=ValueTracker(0.); rt3=ValueTracker(0.); op3=ValueTracker(1.); dm=[ValueTracker(1.) for _ in range(3)]
        star=roots_rig(3,['1','ω','ω²'],ch3,rt3,op3,dm)
        knot=always_redraw(lambda: gdot(D,YEL,.11,min(1.,ch3.get_value()*1.2)))   # where the chain ends
        h0=head('each one cubed = 1',('sum',112,INK),('=',112,INK),('0',128,YEL))
        delta=delta_dark(PAL,.95).move_to([SAFE_L+.7,CAP_Y-.1,0])

        # =============== HOOK: the claim on frame 0; the three roots slide tip to tail and close ===============
        self.add(dial,star,knot,h0,delta)
        self.hit('whoosh',0.); self.hit('stamp',0.)
        self.play(ch3.animate.set_value(1.),delta.arm_to(D+DOWN*.2),run_time=W['together']+.05,rate_func=smooth); self.hit('stamp')
        self.play(Flash(D,color=YEL,line_length=.3,flash_radius=.5),run_time=.6)
        self.at(W['zero_h']-.08)
        self.play(h0[1].animate(rate_func=there_and_back).scale(1.12),Flash(D,color=YEL,line_length=.35,flash_radius=.7),run_time=.6); self.hit('ding',self.t-.55)
        # 'They're the three cube roots of one. So how can they cancel?'
        h1=head('the 3 cube roots of 1',('how do they cancel?',100,YEL))
        self.at(W['they']-.06)
        self.play(ch3.animate.set_value(0.),swap(h0,h1),FadeOut(delta,scale=.85),run_time=.55,rate_func=smooth); self.hit('swipe')
        tags=row(('1³',96,INK),('=',96,INK),('ω³',96,INK),('=',96,INK),('(ω²)³',96,INK),('=',96,INK),('1',112,YEL),y=CAP_Y)
        self.at(W['cube']-.1)
        self.play(FadeIn(tags,shift=UP*.2),run_time=.5); self.hit('pop')
        self.at(W['how']-.06)
        self.play(FadeOut(tags),run_time=.4)

        # ----- B-roll (hard cut): a three-way tug of war, equal pulls 120° apart; the knot never moves -----
        FIG='#AEB6C4'; ROPE='#C9A46A'
        R0=np.array([CX,.75,0]); RX,RY=2.45,.95          # the ring on the ground, seen at an angle
        def cap(a,b,w): return Line(a,b,color=FIG,stroke_width=w).set_cap_style(CapStyleType.ROUND)
        def side_puller(g,s,flip):
            # side view, feet at g, the ring to the right (flip=-1: to the left); braced feet, body leaning back
            P=lambda x,y: g+s*np.array([flip*x,y,0])
            hands=P(.42,1.08)
            fig=VGroup(cap(P(-.12,.8),P(.36,.02),17*s),cap(P(-.12,.8),P(-.32,.02),17*s),
                       cap(P(-.12,.8),P(-.46,1.42),32*s),cap(P(-.42,1.36),hands,14*s),
                       Circle(radius=.21*s,fill_color=FIG,fill_opacity=1,stroke_width=0).move_to(P(-.6,1.76)))
            return fig,hands
        def front_puller(g,s):
            P=lambda x,y: g+s*np.array([x,y,0])
            hands=P(0,.98)
            fig=VGroup(cap(P(0,.85),P(-.3,.02),17*s),cap(P(0,.85),P(.3,.02),17*s),cap(P(0,.85),P(0,1.5),34*s),
                       cap(P(-.2,1.42),hands,13*s),cap(P(.2,1.42),hands,13*s),
                       Circle(radius=.21*s,fill_color=FIG,fill_opacity=1,stroke_width=0).move_to(P(0,1.86)))
            return fig,hands
        def tug():
            j=.025*np.sin(clk.get_value()*29.)
            g=VGroup(Ellipse(width=2*RX+1.6,height=2*RY+.7,fill_color='#1A1F28',fill_opacity=1,stroke_width=0).move_to(R0))
            spots=[(PI/2,.82,'front'),(PI*7/6,1.08,1),(-PI/6,1.08,-1)]
            for a,s,kind in spots:
                gp=R0+np.array([RX*np.cos(a),RY*np.sin(a),0])+np.array([0,j*(1 if kind=='front' else 0),0])
                fig,hands=front_puller(gp,s) if kind=='front' else side_puller(gp+np.array([kind*j,0,0]),s,kind)
                g.add(Line(R0+UP*.05,hands,color=ROPE,stroke_width=8),fig)
            g.add(glow(Ellipse(width=.46,height=.2).move_to(R0+UP*.05),YEL,6))
            return g
        tg=always_redraw(tug)
        cap_b=row(('3 equal pulls',72,INK),y=CAP_Y)
        self.at(W['like'])
        self.remove(dial,star,knot); self.add(tg,cap_b); self.hit('whoosh',self.t-.05)
        self.wait(max(.05,W['never']-.04-self.t))
        # cut back: the pulls are the three arrows, the knot is the centre
        nv=row(('never moves',72,YEL),y=CAP_Y)
        k2=gdot(D,YEL,.12)
        self.remove(tg,cap_b); self.add(dial,star,k2,nv); self.hit('stamp',self.t-.03)
        self.play(Flash(D,color=YEL,line_length=.3,flash_radius=.5),run_time=.6)

        # =============== BUILD: multiplying by ω turns an arrow a third of a turn ===============
        h2=head('multiply by ω',('1/3',110,RED),('turn',110,INK))
        ma=ValueTracker(0.); m_op=ValueTracker(0.)
        def mover():
            o=m_op.get_value(); g=VGroup()
            if o<.01: return nil()
            a=ma.get_value()
            if a>.02: g.add(glow(Arc(radius=.75,start_angle=0,angle=a,arc_center=D),RED,6,o))
            g.add(arrow(D,D+U*ang(a),RED,o,8))
            return g
        mvr=always_redraw(mover)
        xw=T('× ω',56,RED)
        self.at(W['mult']-.06)
        self.add(mvr)
        self.play(swap(h1,h2),FadeOut(VGroup(nv,k2)),*[d.animate.set_value(.28) for d in dm[1:]],m_op.animate.set_value(1.),run_time=.6); self.hit('swipe')
        self.at(W['turns']-.1)
        xw.move_to(D+.75*ang(TAU/6)*1.75)
        self.play(ma.animate.set_value(TAU/3),FadeIn(xw,scale=.8),dm[1].animate.set_value(1.),run_time=.9,rate_func=smooth); self.hit('swipe',self.t-.85)
        self.play(Flash(D+U*ang(TAU/3),color=RED,line_length=.22,flash_radius=.4),run_time=.4); self.hit('pop',self.t-.4)
        # 'Three thirds bring you home. That's why omega cubed is one.'
        self.at(W['three']-.06)
        self.play(ma.animate.set_value(2*TAU/3),dm[2].animate.set_value(1.),FadeOut(xw),run_time=.45,rate_func=smooth); self.hit('swipe',self.t-.4)
        self.play(ma.animate.set_value(TAU),run_time=.5,rate_func=smooth)
        self.at(W['home']-.06)
        self.play(Flash(D+RIGHT*U,color=YEL,line_length=.25,flash_radius=.45),run_time=.5); self.hit('stamp',self.t-.5)
        c3=row(('ω³',110,INK),('=',110,INK),('1',130,YEL),y=CAP_Y)
        self.at(W['cubed']-.25)
        self.play(FadeIn(c3,shift=UP*.2),m_op.animate.set_value(0.),run_time=.5); self.hit('stamp')
        self.remove(mvr)

        # =============== REHOOK (49 %): do the four fourth roots of 1 cancel too? ===============
        h3=head('the 4 fourth roots of 1',('cancel too?',110,YEL))
        ch4=ValueTracker(0.); op4=ValueTracker(0.)
        cross=roots_rig(4,['1','i','−1','−i'],ch4,ValueTracker(0.),op4)
        self.add(cross)
        self.at(W['guess']-.06)
        self.play(swap(h2,h3),op3.animate.set_value(0.),op4.animate.set_value(1.),FadeOut(c3,shift=DOWN*.2),run_time=.7); self.hit('swipe')
        chips=VGroup(*[VGroup(RoundedRectangle(width=2.3,height=.95,corner_radius=.47,stroke_color=INK,stroke_width=4,fill_color='#0E1015',fill_opacity=1),
                               T(t_,54,INK)) for t_ in ('yes','no')]).arrange(RIGHT,buff=.5)
        for c_ in chips: c_[1].move_to(c_[0])
        fit_safe(chips).move_to([CX,CAP_Y,0])
        self.at(W['roots']-.1)
        self.play(LaggedStart(*[FadeIn(c_,scale=1.15) for c_ in chips],lag_ratio=.3),run_time=.5)
        self.hit('pop',self.t-.45); self.hit('pop',self.t-.3)
        self.at(TL['lines'][5]['end']+.05)       # the 0.8 s guess pause
        for k in (0,1):
            self.play(chips[k][0].animate(rate_func=there_and_back).set_stroke(YEL,7),run_time=.24); self.hit('tick',self.t-.22)
        # 'Yes. Equal steps around a circle always cancel. Here's why.'
        h4=head('equal steps around a circle',('always cancel',110,YEL))
        self.at(W['yes']-.06)
        self.play(chips[0][0].animate.set_stroke(YEL,7).set_fill(YEL,.18),chips[0][1].animate.set_color(YEL),chips[1].animate.set_opacity(.25),
                  ch4.animate.set_value(1.),swap(h3,h4),run_time=.8,rate_func=smooth); self.hit('stamp')
        ch5=ValueTracker(0.); op5=ValueTracker(0.)
        penta=roots_rig(5,[None]*5,ch5,ValueTracker(0.),op5,u=1.6)
        self.add(penta)
        self.at(W['equal']+.5)
        self.play(op4.animate.set_value(0.),op5.animate.set_value(1.),FadeOut(chips,shift=DOWN*.2),run_time=.4)
        self.play(ch5.animate.set_value(1.),run_time=.8,rate_func=smooth); self.hit('stamp')
        self.play(Flash(D,color=YEL,line_length=.3,flash_radius=.5),run_time=.5)
        self.at(W['why']-.06)
        self.play(op5.animate.set_value(0.),op3.animate.set_value(1.),run_time=.5)
        self.remove(cross,penta)

        # =============== AHA: turn the whole picture one step ===============
        h5=head('the proof',('turn it all',110,INK),('1/3',110,RED))
        ghost=VGroup(*[DashedLine(D,D+U*ang(TAU*k/3),color=INK,stroke_width=4,dash_length=.14,stroke_opacity=.7) for k in range(3)])
        arc=ValueTracker(0.)
        sweep=always_redraw(lambda: glow(Arc(radius=.75,start_angle=0,angle=max(arc.get_value(),.001),arc_center=D),RED,6,
                                         1. if arc.get_value()>.02 else 0.))
        self.add(sweep)
        self.at(W['turn']-.06)
        self.play(swap(h4,h5),run_time=.45); self.hit('swipe')
        self.play(rt3.animate.set_value(TAU/3),arc.animate.set_value(TAU/3),run_time=.9,rate_func=smooth); self.hit('whoosh',self.t-.9)
        cs=row(('same 3 arrows',72,INK),y=CAP_Y)
        self.at(W['swap']-.1)
        self.play(FadeIn(ghost),FadeIn(cs,shift=UP*.2),run_time=.4); self.hit('stamp')
        self.play(FadeOut(ghost),run_time=.4)
        ct=row(('so the same',72,INK),('total',90,YEL),y=CAP_Y)
        self.at(W['total']-.1)
        self.play(swap(cs,ct),run_time=.45); self.hit('pop')
        # 'But a turn moves every point except the center. So the total is zero.'
        h6=head('a turn moves every point',('except the centre',110,YEL))
        pts=[D+np.array(v) for v in ((1.35,.85,0),(-1.5,1.,0),(-.4,-1.35,0),(.9,-.7,0),(.0,1.7,0))]
        td=ValueTracker(0.); t_op=ValueTracker(0.)
        def tests():
            o=t_op.get_value(); a=td.get_value(); g=VGroup()
            if o<.01: return nil()
            for p in pts:
                r=np.linalg.norm(p-D); a0=np.arctan2(*(p-D)[1::-1])
                g.add(Circle(radius=.11,color=MUTE,stroke_width=3,stroke_opacity=.8*o).move_to(p))
                if a>.02: g.add(Arc(radius=r,start_angle=a0,angle=a,arc_center=D,color=YEL,stroke_width=3,stroke_opacity=.5*o))
                g.add(Dot(D+rot(p-D,a),radius=.09,color=YEL,fill_opacity=o))
            g.add(gdot(D,YEL,.12,o))
            return g
        ts=always_redraw(tests); self.add(ts)
        self.at(W['but']-.06)
        self.play(swap(h5,h6),FadeOut(ct,shift=DOWN*.2),arc.animate.set_value(0.),op3.animate.set_value(.35),t_op.animate.set_value(1.),run_time=.6); self.hit('swipe')
        self.at(W['every']-.25)
        self.play(td.animate.set_value(TAU/3),run_time=1.0,rate_func=smooth); self.hit('whoosh',self.t-1.)
        self.at(W['center']-.1)
        self.play(Flash(D,color=YEL,line_length=.3,flash_radius=.55),run_time=.5); self.hit('pop',self.t-.5)
        tz=row(('total',90,YEL),('=',100,INK),('centre',90,INK),y=CAP_Y)
        self.at(W['so']-.06)
        self.play(t_op.animate.set_value(0.),FadeIn(tz,shift=UP*.2),op3.animate.set_value(1.),run_time=.5)
        self.remove(ts,sweep)

        # =============== PAYOFF: the triangle closes; exam line; loop to frame 0 ===============
        h7=head('each one cubed = 1',('sum',112,INK),('=',112,INK),('0',128,YEL))
        ex=row(('1 + ω + ω²',88,INK),('=',88,INK),('0',104,YEL),y=CAP_Y)
        delta2=delta_dark(PAL,.95).move_to([SAFE_L+.7,CAP_Y-.1,0])
        room=(SAFE_R-.15)-(delta2.get_right()[0]+.25)
        if ex.width>room: ex.scale_to_fit_width(room)
        ex.align_to(np.array([delta2.get_right()[0]+.25,0,0]),LEFT)
        self.at(W['zero']-.35)
        self.play(rt3.animate.set_value(0.),ch3.animate.set_value(1.),swap(h6,h7),swap(tz,ex),FadeIn(delta2,scale=.85),run_time=.7,rate_func=smooth)
        self.add(knot); self.hit('stamp'); self.hit('ding',self.t+.05)
        self.play(Flash(D,color=YEL,line_length=.35,flash_radius=.7),delta2.arm_to(D+DOWN*.2),run_time=.6)
        # 'Follow, and remember.' The chain opens back into the star: the last frame is frame 0.
        self.at(W['follow']+.35)
        self.play(ch3.animate.set_value(0.),FadeOut(ex,shift=DOWN*.15),delta2.arm_rest(),run_time=max(.3,TOTAL-.05-self.t),rate_func=smooth)
        self.at(TOTAL)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def at(self,t):
        dt=t-self.t
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
