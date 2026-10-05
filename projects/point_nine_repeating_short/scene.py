"""0.999... = 1 — vertical Short in the studio's warm cartoon graph-road style.

Render (proof):  manim -r 540,960 --fps 30 scene.py PointNineShort
Render (master): manim -r 1080,1920 --fps 30 scene.py PointNineShort

Every beat is scheduled on the narration clock read from audio/timeline.json.
The zoom is exact: positions are stored as gaps below 1 and drawn at
x = anchor - gap / 10**-k * unit (see src/components/zoom_number_line.py).
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'src'))
from characters.delta import DeltaCharacter
from components.zoom_number_line import ZoomNumberLine
from components.function_road import FunctionRoad

config.frame_height=16
config.frame_width=9

BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'

TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
TOTAL=TL['duration']+.35


def cue(lid,word=None,after=False,nth=1):
    """Start time of a line, or the estimated onset of a word inside it (char-proportional)."""
    l=LINES[lid]
    if word is None:
        return l['start']
    i=-1
    for _ in range(nth):
        i=l['text'].index(word,i+1)
    if after:
        i+=len(word)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def end(lid):
    return LINES[lid]['end']


# Layout (frame is 9 wide x 16 tall; Shorts UI covers y < -5 and the right edge below y ~ 1)
HL_Y=5.55          # headline zone
ROAD_Y=2.0         # number-line road
LEDGER_Y=-0.45     # first ledger row
ROW=.95
LBL=-.95           # road label offset
FS=72              # ledger font size


def tex(s,size=56,color=INK):
    return MathTex(s,font_size=size,color=color)


def nines(k):
    return '0' if k==0 else '0.'+'9'*k


class PointNineShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]

        # ---------------- persistent world ----------------
        line=ZoomNumberLine(y=ROAD_Y,x_left=-3.95,x_right=3.3,anchor_x=2.1,unit=4.4,road_width=34,tick_width=5,tick_scale=1.5)
        self.line=line
        contours=VGroup(*[Line([-4.6,ROAD_Y+o,0],[4.6,ROAD_Y+o,0],color=TEAL,stroke_width=2,stroke_opacity=.08) for o in (-1.3,-.65,.65,1.3)])
        n=ValueTracker(1.)                         # coral point = 1 - 10**-n
        gap_n=lambda: 10**(-n.get_value())
        teal_dot=line.tracked(Dot(radius=.2,color=TEAL),lambda:0.)
        coral_dot=line.tracked(Dot(radius=.12,color=CORAL),gap_n)
        lab_one=line.tracked(tex('1',62),lambda:0.,dy=LBL)
        left_level=[0]
        lab_left=line.tracked(tex('0',62),lambda:10.**(-left_level[0]),dy=LBL)

        delta=DeltaCharacter().scale(1.35)
        delta.move_to([-3.3,0,0]); delta.shift(UP*(ROAD_Y+.16-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        def blink(m):
            t=self.renderer.time%3.4
            f=.15 if 3.22<t<3.34 else 1.
            for e,h in zip(m,eyes_h):
                e.stretch_to_fit_height(h*f)
        delta.eyes.add_updater(blink)

        # headline: the streaming decimal races toward the 1
        hl_one=tex('1',124,TEAL).move_to([3.0,HL_Y,0])
        m=ValueTracker(1.)
        def stream():
            k=int(m.get_value())
            s=tex('0.'+'9'*k,124,CORAL)
            s.move_to([0,HL_Y,0]).align_to([-3.85,0,0],LEFT)
            return s
        hl_stream=always_redraw(stream)

        self.add(contours,line,lab_left,lab_one,teal_dot,coral_dot,delta,hl_stream,hl_one)

        # ---------------- HOOK (0 s) ----------------
        t_ex=cue('h1','exactly')
        self.sfx_ticks(0.,t_ex-.35,8)
        self.play(m.animate.set_value(8.99),n.animate.set_value(8.99),run_time=t_ex-.35,rate_func=lambda u:u**.8)
        # collapse to 0.999... and stamp "= 1"
        hl_num=tex(r'0.999\ldots',124,CORAL)
        hl_eq=tex('=',124)
        head=VGroup(hl_num,hl_eq,hl_one.copy()).arrange(RIGHT,buff=.38).move_to([0,HL_Y,0])
        hl_num.move_to(head[0]); hl_eq.move_to(head[1])
        self.remove(hl_stream)
        frozen=stream(); self.add(frozen)
        # sequential swap in the same slot: never two decimals on screen at once
        self.play(FadeOut(frozen,scale=.85),hl_one.animate.move_to(head[2]),run_time=.14)
        self.play(FadeIn(hl_num,scale=1.15),run_time=.16)
        self.at(t_ex+.05)
        self.sfx.append((self.t,'stamp'))
        self.play(FadeIn(hl_eq,scale=2.2),run_time=.22,rate_func=rush_into)
        self.play(VGroup(hl_num,hl_eq,hl_one).animate.scale(1.06),run_time=.12,rate_func=there_and_back)
        n.set_value(9.)

        # "Not almost one. Exactly one."
        approx=tex(r'\approx',124).move_to(hl_eq)
        self.at(cue('h2','almost')-.12)
        self.play(Succession(FadeOut(hl_eq,run_time=.08),FadeIn(approx,run_time=.1)))
        strike=Line(approx.get_corner(DL)+DL*.12,approx.get_corner(UR)+UR*.12,color=INK,stroke_width=9)
        self.play(Create(strike),run_time=.25)
        self.sfx.append((self.t,'pop'))
        self.at(cue('h2','Exactly')-.08)
        self.play(Succession(FadeOut(VGroup(approx,strike),run_time=.1),FadeIn(hl_eq,scale=1.8,run_time=.18)))
        self.sfx.append((self.t,'stamp'))
        underline=Line(LEFT,RIGHT,color=YELLOW,stroke_width=12).set_width(VGroup(hl_num,hl_one).width+.3).next_to(VGroup(hl_num,hl_eq,hl_one),DOWN,buff=.22)
        self.play(Create(underline),run_time=.35)
        headline=VGroup(hl_num,hl_eq,hl_one)

        # ---------------- LOCK-IN ----------------
        bubble=self.thought_bubble(delta)
        bet=VGroup(tex(r'0.999\ldots',72,CORAL),tex('<',72),tex('1',72,TEAL)).arrange(RIGHT,buff=.22).move_to(bubble[0])
        self.at(cue('l1'))
        self.play(FadeOut(underline,run_time=.3),FadeIn(bubble,scale=.6,run_time=.4))
        self.play(FadeIn(bet[0]),FadeIn(bet[2]),run_time=.3)
        self.at(cue('l1','smaller')-.1)
        self.play(FadeIn(bet[1],scale=1.6),run_time=.3); self.sfx.append((self.t,'pop'))
        self.at(cue('l1','I did'))
        self.play(delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),run_time=.3)
        self.play(delta.arm_rest(),run_time=.35)

        lens=VGroup(Circle(radius=.42,color=INK,stroke_width=7),Line(ORIGIN,DR*.42,color=INK,stroke_width=11))
        lens[1].shift(lens[0].point_at_angle(-PI/4)-lens[1].get_start())
        hand=delta.arms[1].get_end()
        lens.scale(.5).move_to(hand+RIGHT*.2)
        self.at(cue('l2'))
        self.play(FadeOut(VGroup(bubble,bet),scale=.8),FadeIn(lens),run_time=.35)
        self.at(cue('l2','zoom')-.1)
        self.play(lens.animate.scale(2.1).move_to(line.point_of_gap(0)+UL*.12),run_time=.55)
        self.sfx.append((self.t,'pop'))
        badge_lens=lens.copy().scale(.5).move_to([1.1,3.75,0])
        def badge():
            r=int(round(line.k.get_value()))
            s={0:'1',1:'10',2:'100',3:'1000'}.get(r,'10^{%d}'%r)
            return tex(r'\times\,'+s,62).next_to(badge_lens,RIGHT,buff=.16)
        badge_txt=always_redraw(badge)
        self.at(end('l2')-.05)
        self.play(Transform(lens,badge_lens),FadeIn(badge_txt),run_time=.45)

        # ---------------- BODY 1: measure the gap ----------------
        br_op=ValueTracker(0.)
        def bracket():
            x0=line.x_of_gap(gap_n()); x1=line.anchor_x; y=ROAD_Y+.55; op=br_op.get_value()
            g=VGroup(Line([x0,y,0],[x1,y,0],color=YELLOW,stroke_width=14,stroke_opacity=op),
                     Line([x0,y-.2,0],[x0,y+.2,0],color=INK,stroke_width=6,stroke_opacity=op),
                     Line([x1,y-.2,0],[x1,y+.2,0],color=INK,stroke_width=6,stroke_opacity=op))
            return g
        br=always_redraw(bracket); self.add(br)
        gap_word=Text('gap',font_size=44,color=INK)
        gap_word.add_updater(lambda w:w.move_to([(line.x_of_gap(gap_n())+line.anchor_x)/2,ROAD_Y+1.05,0]))
        self.at(cue('b1a'))
        self.play(n.animate.set_value(1.),run_time=.8)
        self.at(cue('b1a','gap')-.1)
        self.play(br_op.animate.set_value(1.),FadeIn(gap_word,shift=DOWN*.15),run_time=.4)
        self.sfx.append((self.t,'pop'))
        self.at(cue('b1a','measure'))
        self.play(delta.arm_to(coral_dot.get_center()),run_time=.4)
        self.play(br_op.animate.set_value(.35),run_time=.25,rate_func=there_and_back)
        self.play(delta.arm_rest(),run_time=.3)

        rows=VGroup()
        def ledger_row(k,i):
            r=VGroup(tex('1',FS,TEAL),tex('-',FS),tex(nines(k),FS,CORAL),tex('=',FS),tex('0.'+'0'*(k-1)+'1',FS))
            r.arrange(RIGHT,buff=.2)
            r.shift([.2-r[3].get_center()[0],LEDGER_Y-i*ROW-r[3].get_center()[1],0])
            return r

        def add_row(k,i,t_left,t_right):
            r=ledger_row(k,i); rows.add(r)
            self.at(t_left); self.play(FadeIn(r[:4],shift=UP*.15),run_time=.3)
            self.at(t_right); self.play(FadeIn(r[4],shift=LEFT*.15),run_time=.3)
            self.sfx.append((self.t,'tick'))
            return r

        def nine_then_zoom(k,t0,old,dn=.35,dz=.6,extra=()):
            # add a nine: the point jumps 10x closer; then zoom 10x: the gap is visible again
            self.at(t0)
            self.play(n.animate.set_value(k+1),run_time=dn); self.sfx.append((self.t,'tick'))
            new=line.tracked(tex(nines(k),62),lambda kk=k:10.**(-kk),dy=LBL).set_opacity(0)
            self.add(new)
            self.sfx.append((self.t,'whoosh'))
            self.play(line.k.animate.set_value(k),old.animate.set_opacity(0),*extra,run_time=dz)
            self.remove(old)
            self.play(new.animate.set_opacity(1),run_time=.2)
            return new

        add_row(1,0,cue('b1b'),cue('b1b','tenth')-.15)
        r2=ledger_row(2,1); r3=ledger_row(3,2); r4=ledger_row(4,3); rows.add(r2,r3,r4)
        self.at(cue('b1c')-.05)
        self.play(FadeOut(gap_word),FadeIn(r2[:4],shift=UP*.15),run_time=.3)
        gap_word.clear_updaters(); self.remove(gap_word)
        # window label after a zoom is the new left end: 0.9, 0.99, ... (gap 10**-k)
        lab_left=nine_then_zoom(1,cue('b1c')+.3,lab_left)
        self.at(cue('b1c','hundredth')-.1)
        self.play(FadeIn(r2[4],shift=LEFT*.15),run_time=.3); self.sfx.append((self.t,'tick'))
        lab_left=nine_then_zoom(2,cue('b1d','new')-.1,lab_left,dn=.25,dz=.45,extra=(FadeIn(r3,shift=UP*.15),))
        lab_left=nine_then_zoom(3,cue('b1d','ten')-.15,lab_left,dn=.25,dz=.45,extra=(FadeIn(r4,shift=UP*.15),))

        # nines that never stop
        r5_left=VGroup(tex('1',FS,TEAL),tex('-',FS),tex(r'0.999\ldots',FS,CORAL)).arrange(RIGHT,buff=.2)
        r5_rel=tex('<',FS); r5_right=tex(r'0.000\,001',FS)
        r5_left.shift([-.05-r5_left.get_right()[0],LEDGER_Y-4*ROW-.2-r5_left.get_center()[1],0])
        r5_rel.next_to(r5_left,RIGHT,buff=.28)
        r5_right.next_to(r5_rel,RIGHT,buff=.28)
        self.at(cue('b1e'))
        self.play(FadeIn(r5_left,shift=UP*.15),FadeOut(lab_left),run_time=.3)
        self.sfx.append((self.t,'whoosh'))
        self.play(n.animate.set_value(11.),line.k.animate.set_value(10.),run_time=cue('b1e','the gap')-self.t-.05,rate_func=smooth)
        self.at(cue('b1e','smaller'))
        self.play(FadeIn(r5_rel),FadeIn(r5_right,shift=LEFT*.15),run_time=.3)
        r5_right2=tex(r'10^{-100}',FS).next_to(r5_rel,RIGHT,buff=.28)
        self.at(cue('b1e','name')-.25)
        self.play(Succession(FadeOut(r5_right,run_time=.1),FadeIn(r5_right2,run_time=.18)))
        self.sfx.append((self.t,'tick'))
        # the only gap that small: zero
        self.at(cue('b1e','The only'))
        self.play(n.animate.set_value(40.),run_time=.7,rate_func=rush_into)
        self.sfx.append((self.t,'chime'))
        r5_eq=tex('=',FS).move_to(r5_rel); r5_zero=tex('0',FS,TEAL).next_to(r5_eq,RIGHT,buff=.28)
        lab0=line.tracked(tex('0',62),lambda:1.,dy=LBL).set_opacity(0)
        self.add(lab0)
        self.at(cue('b1e','zero')-.2)
        self.sfx.append((self.t,'whoosh'))
        self.play(Succession(FadeOut(VGroup(r5_rel,r5_right2),run_time=.1),FadeIn(VGroup(r5_eq,r5_zero),scale=1.4,run_time=.22)),
                  line.k.animate(run_time=1.0,rate_func=smooth).set_value(0.),br_op.animate(run_time=.3).set_value(0))
        self.play(lab0.animate.set_opacity(1),teal_dot.animate.scale(1.6),hl_eq.animate.scale(1.25),run_time=.45,rate_func=there_and_back)
        lab0.set_opacity(1)

        # ---------------- REHOOK 1 + BODY 2: squeeze ----------------
        self.at(cue('r1'))
        self.play(FadeOut(VGroup(rows,r5_left,r5_eq,r5_zero),shift=DOWN*.2),run_time=.4)
        self.at(cue('r1','room')-.1)
        self.play(delta.surprised(),delta.arm_to(teal_dot.get_center()),run_time=.45)
        squeeze=VGroup(tex(r'0.999\ldots',80,CORAL),tex('<',80),tex('x',86),tex('<',80),tex('1',80,TEAL)).arrange(RIGHT,buff=.3).move_to([0,-.5,0])
        xbar=Line(LEFT,RIGHT,color=YELLOW,stroke_width=14).set_width(.6).next_to(squeeze[2],DOWN,buff=.12)
        self.at(cue('r1','squeeze')-.1)
        self.play(FadeIn(squeeze[0]),FadeIn(squeeze[4]),run_time=.25)
        self.play(FadeIn(VGroup(squeeze[1:4],xbar),scale=.6),delta.arm_rest(),delta.smile(),run_time=.35)
        self.sfx.append((self.t,'pop'))

        x_head=VGroup(tex('x',86),tex('=',80),tex('0.',80)).arrange(RIGHT,buff=.2)
        slots=VGroup(*[Line(LEFT*.2,RIGHT*.2,color=INK,stroke_width=7) for _ in range(7)]).arrange(RIGHT,buff=.12)
        dots=tex(r'\ldots',80)
        slot_line=VGroup(x_head,slots,dots).arrange(RIGHT,buff=.16,aligned_edge=DOWN).move_to([0,-2.3,0])
        slots.align_to(x_head[2],DOWN).shift(DOWN*.02); dots.align_to(x_head[2],DOWN)
        digits=[None]*7
        def roll(i,t_lock,lo=0):
            seq=list(range(lo,10)); step=min(.07,max(.03,(t_lock-self.t)/len(seq)))
            self.at(t_lock-step*len(seq))
            cur=None
            for d in seq:
                g=tex(str(d),80,CORAL if d==9 else INK).next_to(slots[i],UP,buff=.1)
                if cur is not None: self.remove(cur)
                self.add(g); cur=g
                self.sfx.append((self.t,'tick'))
                self.wait(step)
            digits[i]=cur
            self.play(slots[i].animate.set_color(YELLOW).set_stroke(width=11),run_time=.12)
        self.at(cue('b2a'))
        self.play(FadeIn(slot_line,shift=UP*.15),run_time=.35)
        roll(0,cue('b2a','nine'))
        roll(1,cue('b2b','nine'))
        roll(2,cue('b2b','next',after=True,nth=2))
        t=cue('b2c','forced')
        for i in range(3,7):
            roll(i,t+.25*(i-3),lo=8)
        # the forced string is 0.999... again
        written=VGroup(x_head[2],slots,dots,*[d for d in digits])
        x_eq=tex(r'0.999\ldots',80,CORAL).next_to(x_head[1],RIGHT,buff=.18)
        self.at(cue('b2c','wrote')-.05)
        self.play(Succession(FadeOut(written,run_time=.15),FadeIn(x_eq,run_time=.25)))
        self.play(Indicate(x_eq,color=CORAL,scale_factor=1.12),Indicate(hl_num,color=CORAL,scale_factor=1.08),run_time=.7)
        self.sfx.append((self.t,'chime'))
        strike2=Line(squeeze[1].get_corner(DL)+DL*.1,squeeze[1].get_corner(UR)+UR*.1,color=INK,stroke_width=10)
        self.at(cue('b2c','again'))
        self.play(Create(strike2),run_time=.3)
        self.play(teal_dot.animate.scale(1.5),run_time=.6,rate_func=there_and_back)

        # ---------------- REHOOK 2 + BODY 3: thirds ----------------
        self.at(cue('r2'))
        self.play(FadeOut(VGroup(squeeze,xbar,strike2,x_head[:2],x_eq),shift=DOWN*.2),run_time=.35)
        third_ticks=VGroup(*[Line(UP*.26,DOWN*.26,color=INK,stroke_width=6).move_to(line.point_of_gap(1-j/3)+UP*.55) for j in (1,2)])
        self.at(cue('r2','three'))
        self.play(FadeIn(third_ticks,shift=DOWN*.1),delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),run_time=.35)
        self.play(delta.arm_rest(),run_time=.3)

        segs=VGroup(*[Line(line.point_of_gap(1-j/3)+UP*.55,line.point_of_gap(1-(j+1)/3)+UP*.55,color=YELLOW,stroke_width=16) for j in range(3)])
        rowA=VGroup(tex(r'\tfrac{1}{3}',86),tex('=',FS),tex(r'0.333\ldots',FS)).arrange(RIGHT,buff=.25)
        rowB=VGroup(tex(r'3\times\tfrac{1}{3}',86),tex('=',FS),tex(r'3\times 0.333\ldots',FS)).arrange(RIGHT,buff=.25)
        rowC=VGroup(tex('1',86,TEAL),tex('=',80),tex(r'0.999\ldots',80,CORAL)).arrange(RIGHT,buff=.25)
        eq_x=-(rowB[2].width-rowB[0].width)/2   # centre the widest row on the frame
        for r,y in ((rowA,-.5),(rowB,-1.95),(rowC,-3.45)):
            r.shift([eq_x-r[1].get_center()[0],y-r[1].get_center()[1],0])
        assert rowB.get_right()[0]<3.6 and rowB.get_left()[0]>-4.2, rowB.get_right()
        self.at(cue('b3a'))
        self.play(FadeIn(rowA[0],shift=UP*.15),Create(segs[0]),run_time=.45)
        self.at(cue('b3a','zero'))
        self.play(FadeIn(rowA[1:],shift=LEFT*.15),run_time=.35)
        self.at(cue('b3b','three')-.15)
        self.play(FadeIn(rowB,shift=UP*.15),run_time=.35); self.sfx.append((self.t,'pop'))
        self.play(TransformFromCopy(segs[0],segs[1]),run_time=.35)
        self.play(TransformFromCopy(segs[1],segs[2]),run_time=.35)
        self.sfx.append((self.t,'tick'))
        self.at(cue('b3c','is one')-.05)
        self.play(FadeIn(rowC[0],shift=UP*.15),Flash(teal_dot.get_center(),color=YELLOW,line_length=.25,flash_radius=.35),run_time=.45)
        self.at(cue('b3c','is zero')-.05)
        self.play(FadeIn(rowC[1:],shift=LEFT*.15),run_time=.4)
        self.sfx.append((self.t,'chime'))
        c_bar=Line(LEFT,RIGHT,color=YELLOW,stroke_width=14).set_width(rowC.width+.3).next_to(rowC,DOWN,buff=.15)
        self.play(Create(c_bar),teal_dot.animate.scale(1.5),run_time=.5)
        self.play(teal_dot.animate.scale(1/1.5),run_time=.4)

        # ---------------- CLOSE ----------------
        self.at(cue('c1'))
        self.play(FadeOut(VGroup(rowA,rowB,third_ticks,segs),shift=DOWN*.15),FadeOut(VGroup(lens,badge_txt)),run_time=.4)
        ghost=Dot(radius=.12,color=CORAL,fill_opacity=.55)
        gk=ValueTracker(1.)
        line.tracked(ghost,lambda:10**(-gk.get_value()))
        realR=tex(r'\mathbb{R}',70).move_to([2.95,ROAD_Y+LBL,0])
        self.at(cue('c1','real')-.05)
        self.play(FadeIn(realR,scale=1.3),FadeIn(ghost),run_time=.35)
        self.play(gk.animate.set_value(2.6),run_time=cue('c1',"It's")-self.t-.1,rate_func=linear)
        self.play(FadeOut(ghost),run_time=.2)
        ghost.clear_updaters()
        name_top=tex(r'0.999\ldots',72,CORAL).move_to(line.point_of_gap(0)+UP*1.0+LEFT*.35)
        self.play(FadeIn(name_top,shift=DOWN*.15),teal_dot.animate.scale(1.45),run_time=.4)
        self.play(teal_dot.animate.scale(1/1.45),run_time=.3)
        self.at(cue('c1','different')-.1)
        self.play(Indicate(name_top,color=CORAL,scale_factor=1.12),Indicate(lab_one,color=TEAL,scale_factor=1.25),run_time=.7)

        # ---------------- CTA: the same zoom, next on a curve ----------------
        self.at(cue('cta')-.1)
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),
                  FadeOut(VGroup(lab0,lab_one,name_top,realR,coral_dot,teal_dot,rowC,c_bar)),
                  line.tick_opacity.animate.set_value(0.),run_time=.2)
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.05),run_time=.15)
        self.play(delta.arm_rest(),run_time=.2)
        f=lambda x:.16*(x+1.2)**2-.62
        fprime=lambda x:.32*(x+1.2)
        curve=FunctionRoad(f,(-3.95,3.3),1.,1.,origin=UP*(ROAD_Y-2.4))
        curve.road.set_stroke(width=34); curve.centerline.set_stroke(width=3)
        x0=.85
        self.at(cue('cta','Next')-.05)
        delta_target=delta.copy(); delta_target.shift(UP*(curve.point(-3.3)[1]+.16-delta.get_bottom()[1]))
        new_contours=VGroup(*[ParametricFunction(lambda t,o=o:curve.point(t)+UP*o,t_range=[-4.6,4.6,.08],stroke_color=TEAL,stroke_width=2,stroke_opacity=.08) for o in (-1.3,-.65,.65,1.3)])
        self.sfx.append((self.t,'whoosh'))
        self.play(Transform(line.road,curve.road),Transform(line.centerline,curve.centerline),Transform(contours,new_contours),
                  delta.animate.shift(UP*(delta_target.get_bottom()[1]-delta.get_bottom()[1])),run_time=.7)
        for mob in (lab0,lab_one,coral_dot,teal_dot):
            mob.clear_updaters()
        p0=Dot(curve.point(x0),radius=.16,color=TEAL)
        tangent=curve.line_at(x0,fprime(x0),3.6,color=TEAL).set_stroke(width=10)
        self.at(cue('cta','zoom')-.15)
        big_lens=lens.copy().scale(2.4).move_to(curve.point(x0)+UP*.05)
        self.play(FadeIn(p0,scale=1.5),FadeIn(big_lens,scale=.4),run_time=.5)
        self.at(cue('cta','derivative')-.1)
        self.play(Create(tangent),run_time=.6)
        self.sfx.append((self.t,'chime'))
        fp=tex(r"f'(x)",90,TEAL).move_to(curve.point(x0)+UP*1.5+LEFT*1.1)
        self.play(FadeIn(fp,shift=UP*.1),run_time=.35)
        self.at(TOTAL-.05)

        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t},indent=1))

    # ---------------- helpers ----------------
    @property
    def t(self):
        return self.renderer.time

    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3:
            self.wait(dt)
        elif dt<-.06:
            self.drift.append((round(t,3),round(-dt,3)))

    def sfx_ticks(self,t0,t1,count):
        for i in range(count):
            self.sfx.append((t0+(t1-t0)*(i/count)**(1/.8),'tick'))

    def thought_bubble(self,delta):
        head=delta.head.get_center()
        main=Ellipse(width=4.5,height=1.5,color=INK,stroke_width=5,fill_color='#FFFDF6',fill_opacity=1).move_to([.25,3.95,0])
        puffs=VGroup(Circle(radius=.11,color=INK,stroke_width=4,fill_color='#FFFDF6',fill_opacity=1).move_to(head+RIGHT*.62+UP*.1),
                     Circle(radius=.17,color=INK,stroke_width=4,fill_color='#FFFDF6',fill_opacity=1).move_to(head+RIGHT*1.05+UP*.25))
        return VGroup(main,puffs)
