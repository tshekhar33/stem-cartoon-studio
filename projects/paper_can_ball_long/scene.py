"""Why Paper Can Wrap a Can, but Never a Ball — 16:9 long video, one Scene per chapter.

Proof (one chapter): manim -r 960,540 --fps 30 --disable_caching scene.py Open
Master: tools/build.sh master

Structure (RETENTION_PLAYBOOK.md owner tactics, 2026-10-17): explain-then-twist hook < 10 s; straw payoff;
paper's one rule; ball (too much paper / too little skin); pizza tease; string-circle test; the one number
(curvature = product of two directions); pizza payoff (Theorema Egregium); maps.
"""
from common import *  # noqa: F401,F403


def number_card():
    return VGroup(RoundedRectangle(width=2.9,height=1.6,corner_radius=.15,stroke_color=INK,stroke_width=4,fill_color=PAPER,fill_opacity=1),
                  VGroup(head('one number',46),tex('?',96,CORAL)).arrange(DOWN,buff=.05)).move_to([6.35,2.2,0])


def static(*ms):
    for m in ms: m.clear_updaters()
    return VGroup(*ms)


# sheet used for the can: 12 x 4 squares
CR=1.25; CW=2*np.pi*CR; CH=CW/3; NU,NV=36,8
UVS=sheet_grid(CW,CH,NU,NV)


def sheet_colors(base=TEAL,hi=None,hicol=CORAL):
    def f(i,j):
        if hi is not None and (i//3,j//2)==hi: return hicol
        return base
    return f


def fold(UV,a):
    """Fold the sheet along its vertical middle line by angle a (right half swings toward the camera). Isometric."""
    u,v=UV[...,0],UV[...,1]
    x=np.where(u>0,u*np.cos(a),u); y=np.where(u>0,-u*np.sin(a),0*u)
    return np.stack([x,y,v],-1)


class PaperRig:
    """Flat sheet <-> can (roll k), fold angle, highlighted square; drawn with draw_mesh every frame."""
    def __init__(s,cam,R=CR,UV=UVS,hi=None,base=TEAL,back='#BFE3E0',op=1.):
        s.cam=cam; s.R=R; s.UV=UV; s.k=ValueTracker(0.); s.fa=ValueTracker(0.); s.op=ValueTracker(op)
        s.hi=hi; s.base=base; s.back=back; s.gop=ValueTracker(1.)
    def points(s):
        P=roll(s.UV,s.k.get_value(),s.R)
        if s.fa.get_value()>1e-3: P=fold(s.UV,s.fa.get_value())
        return P
    def mob(s):
        o=s.op.get_value()
        if o<.01: return VMobject()
        return draw_mesh(s.cam,s.points(),sheet_colors(s.base,s.hi),back=s.back,grid=(3,2),grid_op=.6*s.gop.get_value(),outline_w=4,opacity=o)


# ======================================================================= OPEN (hook + straw)
class Open(Chapter):
    CH='open'

    def construct(self):
        self.setup_chapter()
        cam=Cam(el=14,az=-90,scale=1.5,cx=HX,cy=-.85)
        pr=PaperRig(cam,hi=(5,1)); pr.k.set_value(1.)
        pm=always_redraw(pr.mob)
        h0=hl(head('a can',96),tex('=',104),head('a rolled-up rectangle',96,TEAL))
        self.add(pm,h0)
        self.hit('whoosh',0.); self.hit('stamp',0.)
        # 'A can is just a rolled-up rectangle.' -> it unrolls as the words land
        self.play(cam.az.animate.set_value(-80.),run_time=.6,rate_func=smooth)
        self.play(pr.k.animate.set_value(0.),cam.az.animate.set_value(-90.),run_time=on('h1',3)-.15-self.t,rate_func=smooth); self.hit('swipe')
        # 'Unroll the label, and not one square stretches.' -> roll it back: the coral square never changes
        ns=hl(tex('0',120,CORAL),head('stretch',100))
        self.play(pr.k.animate.set_value(1.),run_time=max(.5,on('h1',4)-.05-self.t),rate_func=smooth)
        self.play(swap(h0,ns,'scale'),run_time=.36); self.hit('stamp'); self.reveal('chime')
        self.play(pr.k.animate.set_value(.0),run_time=.75,rate_func=smooth)
        # 'So why can't the same paper wrap a ball?'
        Rs=1.45
        cam2=Cam(el=24,az=-60,scale=1.22,cx=3.9,cy=-.7)
        UV2=sheet_grid(4.4,4.4,26,26)
        press=ValueTracker(0.); pleat=ValueTracker(0.); lift=ValueTracker(2.4)
        def ballmob():
            P2=drape(UV2,Rs,press.get_value(),pleat.get_value())+np.array([0,0,lift.get_value()])
            v=cam2.basis()[0]
            return VGroup(ball_disc(cam2,Rs),draw_mesh(cam2,P2,PAPER,back='#E8E1D0',grid=(2,2),grid_op=.5,outline_w=3,
                                                       cull=lambda p: np.dot(unit(p),v)<.0 and press.get_value()>.5))
        bm=always_redraw(ballmob)
        self.at(cue('h2')-.05)
        self.add(bm)
        self.play(cam.cx.animate.set_value(-3.7),cam.k.animate.set_value(.8),pr.k.animate.set_value(1.),FadeIn(bm),FadeOut(ns,shift=UP*.3),run_time=.6,rate_func=smooth); self.hit('whoosh')
        ok=tex(r'\checkmark',110,TEAL).move_to([-3.7,1.75,0])
        self.play(FadeIn(ok,scale=1.6),lift.animate.set_value(0.),run_time=.45); self.hit('pop')
        self.play(press.animate.set_value(1.),run_time=.5,rate_func=smooth)
        self.at(cue('h2','ball')-.1)
        self.play(pleat.animate.set_value(1.),run_time=.42,rate_func=rush_from); self.hit('tear'); self.reveal('low')
        no=tex(r'\times',130,CORAL).move_to([3.9,2.05,0])
        self.play(FadeIn(no,scale=1.6),run_time=.2); self.hit('stamp')
        # 'Both are round. So what is the ball doing that a can never does?'
        hard=VGroup(VGroup(head('what does a',92),head('ball',104,CORAL),head('do',92)).arrange(RIGHT,buff=.22),
                    VGroup(head('that a',92),head('can',104,TEAL),head('never does?',92)).arrange(RIGHT,buff=.22)).arrange(DOWN,buff=.1)
        fit(hard,12.).move_to([HX,HY-.2,0])
        self.at(on('h3',1)-.05)
        self.play(FadeIn(hard,shift=UP*.12,run_time=.5)); self.hit('stamp')
        self.play(cam2.az.animate.set_value(-40.),cam.az.animate.set_value(-70.),run_time=1.4,rate_func=there_and_back)

        # ---------------- predict: 'just more curved?' -> the straw ----------------
        mc=hl(head('a ball is just',90),head('more curved?',104,CORAL))
        self.at(cue('p1')+.02)
        self.play(swap(hard,mc),self.delta.arm_to(self.delta.get_top()+UP*.5+RIGHT*.5),run_time=.36); self.hit('swipe')
        self.play(self.delta.arm_rest(),run_time=.3)
        arcs=VGroup(*[Arc(radius=Rs*cam2.k.get_value()+.3,start_angle=a0,angle=.9,arc_center=[3.9,-.7,0],color=CORAL,stroke_width=8).add_tip(tip_length=.2) for a0 in (.6,2.2)])
        self.play(Create(arcs),run_time=.5)
        # the straw
        SR=.3; SW=2*np.pi*SR; SH=3.2
        UVst=sheet_grid(SW,SH,18,8)
        camS=Cam(el=14,az=-90,scale=1.2,cx=-.1,cy=-.85)
        sk=ValueTracker(0.); sop=ValueTracker(0.)
        straw=always_redraw(lambda: VMobject() if sop.get_value()<.01 else draw_mesh(camS,roll(UVst,sk.get_value(),SR),YELLOW,back='#F6DE8C',grid=(3,2),grid_op=.55,outline_w=3.5,opacity=sop.get_value()))
        st=hl(head('a straw',100,GOLD),minor=True)
        self.at(on('p2',0)-.05)
        self.add(straw)
        self.play(swap(mc,st),sop.animate.set_value(1.),FadeOut(arcs),run_time=.45); self.hit('pop')
        tight=hl(head('a straw',100,GOLD),head('curves tighter',96),minor=True)
        rad=VGroup(DoubleArrow([-.1,1.4,0],[-.1+.36,1.4,0],buff=0,color=CORAL,stroke_width=5,tip_length=.14),
                   DoubleArrow([3.9,1.4,0],[3.9+Rs*cam2.k.get_value(),1.4,0],buff=0,color=CORAL,stroke_width=5,tip_length=.14))
        self.at(on('p2',2)-.05)
        self.play(swap(st,tight),sk.animate.set_value(.6),FadeIn(rad),run_time=.5); self.hit('stamp')
        wr=hl(head('still wraps',100,TEAL),tex(r'\checkmark',110,TEAL),minor=True)
        self.at(on('p2',5)-.3)
        self.play(sk.animate.set_value(1.),run_time=.6,rate_func=smooth)
        self.play(swap(tight,wr,'scale'),FadeOut(rad),run_time=.36); self.hit('ding'); self.reveal('chime')
        # 'So it's not how much it curves. It comes down to one number...'
        nh=hl(head('not',96),head('how much',104,CORAL),head('it curves',96))
        strike=Line([0,0,0],[1,0,0],color=INK,stroke_width=8)
        self.at(cue('p3','not how')-.1)
        self.play(swap(wr,nh),run_time=.36); self.hit('stamp')
        strike.put_start_and_end_on(nh[1].get_left()+LEFT*.1,nh[1].get_right()+RIGHT*.1)
        self.play(Create(strike),run_time=.25)
        card=number_card()
        self.at(cue('p3','one number')-.12)
        self.play(FadeIn(card,scale=.6),run_time=.6); self.hit('stamp')
        self.riser(.6,self.t)
        self.play(Indicate(card[1][1],color=CORAL,scale_factor=1.3),run_time=.6)
        # 'I believed the more curved answer for years. Let's test it properly.'
        self.at(cue('p4')+.05)
        self.play(self.delta.arm_to(self.delta.get_top()+UP*.6+RIGHT*.15),self.delta.surprised(),run_time=.25)
        self.play(self.delta.arm_rest(),run_time=.25)
        self.at(self.T1-.8)
        self.play(FadeOut(VGroup(ok,no,nh,strike)),FadeOut(static(pm,bm,straw)),run_time=.7)
        self.finish()


# ======================================================================= PAPER'S ONE RULE, THE CAN, THE CONE
class Paper(Chapter):
    CH='paper'

    def construct(self):
        self.setup_chapter()
        card=number_card()
        self.add(card)
        cam=Cam(el=12,az=-90,scale=1.4,cx=HX-.4,cy=-1.0)
        pr=PaperRig(cam,hi=None,base=PAPER,back='#E8E1D0'); pr.gop.set_value(0.); pr.op.set_value(0.)
        pm=always_redraw(pr.mob); self.add(pm)
        rule=hl(head('paper:',96),head('bend',104,TEAL),tex(r'\checkmark',104,TEAL))
        self.play(pr.op.animate.set_value(1.),FadeIn(rule[0],shift=UP*.3),run_time=.45); self.hit('swipe')
        self.at(cue('s1a','bend')-.1)
        self.play(FadeIn(rule[1:],scale=1.3),pr.k.animate(rate_func=there_and_back).set_value(.45),run_time=.9); self.hit('pop')
        rule2=hl(head('paper:',96),head('bend',104,TEAL),tex(r'\checkmark',104,TEAL),head('stretch',104,CORAL),tex(r'\times',104,CORAL))
        tug=VGroup(Arrow([-5.4,-1.0,0],[-6.2,-1.0,0],buff=0,color=CORAL,stroke_width=8),Arrow([5.8,-1.0,0],[6.6,-1.0,0],buff=0,color=CORAL,stroke_width=8))
        self.at(cue('s1a','stretch')-.15)
        self.play(FadeOut(rule,run_time=.05),FadeIn(rule2[:3],run_time=.05),FadeIn(rule2[3:],scale=1.3,run_time=.3),FadeIn(tug,shift=LEFT*.1,run_time=.3),
                  pm.animate(rate_func=there_and_back,run_time=.5).stretch(1.05,0)); self.hit('stamp'); self.hit('tear',self.t-.2)
        self.play(FadeOut(tug),run_time=.15)
        # 'Draw squares on it. Roll it, curl it, fold it. Every square keeps its sides and its corners.'
        pr.base=TEAL; pr.back='#BFE3E0'; pr.hi=(5,1)
        sq=hl(head('draw squares',100),minor=True)
        self.at(on('s1b',0)-.05)
        self.play(swap(rule2,sq),pr.gop.animate.set_value(1.),run_time=.5); self.hit('swipe')
        for k,(trk,val) in enumerate(((pr.k,.55),(pr.k,0.),(pr.fa,1.1))):
            self.at(on('s1b',k+1)-.08)
            self.play(trk.animate.set_value(val),run_time=.45,rate_func=smooth,fast=True); self.hit('whoosh' if k<2 else 'click')
        keep=hl(head('every square',96),head('stays a square',104,CORAL))
        self.at(on('s1b',4)-.06)
        self.play(swap(sq,keep,'scale'),pr.fa.animate.set_value(0.),run_time=.5); self.hit('stamp')
        self.play(pr.k.animate(rate_func=there_and_back).set_value(.7),run_time=1.2)
        # 'Roll it into a can, and the squares just curve around. Up the side, the lines stay perfectly straight.'
        can=hl(head('roll it into a can',100,TEAL),minor=True)
        self.at(cue('s1c','can')-.25)
        self.play(swap(keep,can),pr.k.animate.set_value(1.),cam.el.animate.set_value(16.),run_time=.9,rate_func=smooth); self.hit('whoosh')
        self.play(cam.az.animate.set_value(-70.),run_time=1.0,rate_func=smooth)
        ver=always_redraw(lambda: VGroup(*[Line(cam.P(roll(UVS[i:i+1,0:1],1.,CR)[0,0]),cam.P(roll(UVS[i:i+1,-1:],1.,CR)[0,0]),color=GOLD,stroke_width=9)
                                           for i in range(0,NU,6) if np.dot(roll(UVS[i:i+1,0:1],1.,CR)[0,0]-np.array([0,CR,0]),cam.basis()[0])>0]))
        stl=hl(head('up the side:',92),head('straight',108,GOLD))
        self.at(cue('s1c','straight')-.35)
        self.play(swap(can,stl),FadeIn(ver),run_time=.4); self.hit('stamp')
        self.play(cam.az.animate.set_value(-100.),run_time=.75,rate_func=smooth)
        # 'That's why the label peels off as a flat rectangle. Around, times height. You know this one.'
        self.at(cue('s1d')+.02)
        fr=hl(head('a flat rectangle',104,TEAL),minor=True)
        self.play(FadeOut(ver.clear_updaters()),swap(stl,fr),pr.k.animate.set_value(0.),cam.az.animate.set_value(-90.),cam.el.animate.set_value(10.),run_time=1.2,rate_func=smooth); self.hit('swipe')
        L0=cam.P(np.array([-CW/2,0,-CH/2])); L1=cam.P(np.array([CW/2,0,-CH/2])); T1=cam.P(np.array([CW/2,0,CH/2]))
        aw=VGroup(DoubleArrow(L0+DOWN*.4,L1+DOWN*.4,buff=0,color=GOLD,stroke_width=7,tip_length=.25),head('around',64,GOLD).next_to((L0+L1)/2+DOWN*.4,DOWN,buff=.12))
        ah=VGroup(DoubleArrow(L1+RIGHT*.35,T1+RIGHT*.35,buff=0,color=CORAL,stroke_width=7,tip_length=.25),head('height',64,CORAL).next_to((L1+T1)/2+RIGHT*.35,RIGHT,buff=.12))
        area=hl(head('area',96),tex('=',104),head('around',100,GOLD),tex(r'\times',104),head('height',100,CORAL))
        self.at(cue('s1d','Around')-.12)
        self.play(GrowFromCenter(aw),swap(fr,area),run_time=.4); self.hit('stamp')
        self.play(GrowFromCenter(ah),run_time=.3); self.hit('stamp')
        self.at(cue('s1d','You know')-.1)
        self.play(Circumscribe(area,color=YELLOW,buff=.12),run_time=.8)
        # 'Quick guess. Can paper wrap a cone? It's pointy, and curved.'
        s_len=2.6; theta=2*np.pi*.36
        RA=np.stack(np.meshgrid(np.linspace(0,s_len,10),np.linspace(0,theta,40),indexing='ij'),-1)
        camC=Cam(el=18,az=-75,scale=1.55,cx=HX,cy=-.7)
        cc=ValueTracker(theta/(2*np.pi)); cop=ValueTracker(0.)
        def cone():
            if cop.get_value()<.01: return VMobject()
            P=cone_roll(RA,cc.get_value(),s_len)
            P=P-np.array([0,0,s_len*.45])
            # stripes on the party hat
            return draw_mesh(camC,P,lambda i,j: YELLOW if (j//4)%2 else CORAL,back='#F6DE8C',grid=None,outline_w=4,opacity=cop.get_value())
        cm=always_redraw(cone)
        gq=hl(head('quick guess:',90),head('a cone?',108,CORAL))
        self.at(cue('s1e')+.02)
        self.add(cm)
        self.play(FadeOut(VGroup(aw,ah)),pr.op.animate.set_value(0.),cop.animate.set_value(1.),swap(area,gq),run_time=.6); self.hit('pop')
        self.play(camC.az.animate.set_value(-55.),run_time=1.4,rate_func=there_and_back)
        self.play(self.delta.arm_to(self.delta.get_top()+UP*.6+RIGHT*.4),run_time=.3)
        # 'Yes. A party hat unrolls into a flat fan. Curved around, straight down the side, just like the can.'
        yes=hl(head('yes',110,TEAL),tex(r'\checkmark',110,TEAL))
        self.at(cue('s1f')-.3)
        self.play(swap(gq,yes,'scale'),self.delta.arm_rest(),self.delta.smile(),run_time=.36); self.hit('stamp'); self.reveal('chime')
        fan=hl(head('unrolls into',92),head('a flat fan',104,GOLD),minor=True)
        self.at(cue('s1f','party hat')-.1)
        self.hit('whoosh')
        self.play(cc.animate.set_value(1.),camC.el.animate.set_value(70.),swap(yes,fan),run_time=1.3,rate_func=smooth); self.hit('ding')
        gens=always_redraw(lambda: VGroup(*[Line(camC.P(cone_roll(RA[0:1,j:j+1],cc.get_value(),s_len)[0,0]-np.array([0,0,s_len*.45])),
                                                 camC.P(cone_roll(RA[-1:,j:j+1],cc.get_value(),s_len)[0,0]-np.array([0,0,s_len*.45])),color=TEAL,stroke_width=7) for j in range(0,40,8)]))
        sd=hl(head('curved around,',92),head('straight down',104,TEAL),minor=True)
        self.at(cue('s1f','Curved')-.1)
        self.play(cc.animate.set_value(theta/(2*np.pi)),camC.el.animate.set_value(18.),swap(fan,sd),run_time=.85,rate_func=smooth)
        self.at(cue('s1f','straight down')-.1)
        self.play(FadeIn(gens),run_time=.3); self.hit('stamp')
        lk=hl(head('just like',92),head('the can',104,TEAL),minor=True)
        self.at(cue('s1f','just like')-.1)
        self.play(swap(sd,lk),run_time=.36)
        self.at(self.T1-.5)
        self.play(FadeOut(VGroup(lk)),FadeOut(static(cm,gens,pm)),run_time=.4)
        self.finish()


# ======================================================================= THE BALL: too much paper, too little skin
def gore_shape(k,n,Rf,cx,cy,gap_scale=1.):
    """Flat gore k of n for a ball of radius Rf (true widths: half-width = Rf*(pi/n)*cos(lat))."""
    xs=[];ys=[]
    lats=np.linspace(-np.pi/2,np.pi/2,41)
    c=cx+(k-(n-1)/2)*Rf*(2*np.pi/n)*gap_scale
    left=[np.array([c-Rf*np.pi/n*np.cos(la),cy+Rf*la,0]) for la in lats]
    right=[np.array([c+Rf*np.pi/n*np.cos(la),cy+Rf*la,0]) for la in lats[::-1]]
    return left+right


class Ball(Chapter):
    CH='ball'

    def construct(self):
        self.setup_chapter()
        card=number_card(); self.add(card)
        Rs=1.6
        cam=Cam(el=24,az=-60,scale=1.25,cx=HX,cy=-1.25)
        UV=sheet_grid(4.8,4.8,30,30)
        press=ValueTracker(0.); pleat=ValueTracker(0.); lift=ValueTracker(.5); pop=ValueTracker(0.); ring=ValueTracker(0.)
        def scene3d():
            if pop.get_value()<.01: return VMobject()
            v=cam.basis()[0]
            P=drape(UV,Rs,press.get_value(),pleat.get_value())+np.array([0,0,lift.get_value()])
            g=VGroup(ball_disc(cam,Rs,op=pop.get_value()),
                     draw_mesh(cam,P,lambda i,j: TEAL if ((i//3)+(j//3))%2 else '#3DB7B4',back='#BFE3E0',grid=(3,3),grid_op=.5,outline_w=3,
                               cull=lambda p: np.dot(unit(p),v)<0 and press.get_value()>.5,opacity=pop.get_value()))
            if ring.get_value()>.01:
                rho=1.95; ph=np.linspace(0,2*np.pi,181)
                pts=drape(np.stack([rho*np.cos(ph),rho*np.sin(ph)],-1)[None],Rs,press.get_value(),pleat.get_value())[0]+np.array([0,0,lift.get_value()])
                seg=[];out=VGroup()
                for p in pts:
                    if np.dot(unit(p),v)>=0: seg.append(cam.P(p))
                    else:
                        if len(seg)>1: out.add(VMobject(stroke_color=CORAL,stroke_width=9,stroke_opacity=ring.get_value()).set_points_as_corners(seg))
                        seg=[]
                if len(seg)>1: out.add(VMobject(stroke_color=CORAL,stroke_width=9,stroke_opacity=ring.get_value()).set_points_as_corners(seg))
                g.add(out)
            return g
        sm=always_redraw(scene3d); self.add(sm)
        h=hl(head('same squares,',92),head('on a ball',104,CORAL))
        self.play(pop.animate.set_value(1.),FadeIn(h,shift=UP*.3),run_time=.5); self.hit('swipe')
        self.play(lift.animate.set_value(.3),cam.az.animate.set_value(-50.),run_time=max(.4,on('s2b',0)-.08-self.t),rate_func=smooth)
        top=hl(head('the top:',96),head('fine',108,TEAL),tex(r'\checkmark',108,TEAL),minor=True)
        self.play(lift.animate.set_value(0.),press.animate.set_value(.55),swap(h,top),run_time=.6,rate_func=smooth); self.hit('pop')
        edge=hl(head('toward the edge...',100,CORAL),minor=True)
        self.at(on('s2b',2)-.05)
        self.play(press.animate.set_value(1.),pleat.animate.set_value(.25),swap(top,edge),run_time=.7,rate_func=smooth)
        tm=hl(head('too much',108,CORAL),head('paper',104))
        self.at(cue('s2b','too much')-.1)
        self.play(ring.animate.set_value(1.),pleat.animate.set_value(.55),swap(edge,tm),run_time=.5); self.hit('stamp')
        wr=hl(head('it bunches into',96),head('wrinkles',108,CORAL),minor=True)
        self.at(on('s2b',4)-.05)
        self.play(pleat.animate.set_value(1.),swap(tm,wr,'scale'),run_time=.6,rate_func=rush_from); self.hit('tear'); self.reveal('low')
        self.play(cam.az.animate.set_value(-75.),run_time=1.0,rate_func=smooth)

        # ---------------- peel the ball: strips with gaps ----------------
        n=8; Rf=1.25
        ow=hl(head('the other way:',96),head('peel a ball',104,GOLD))
        self.at(cue('s2c','other way')-.15)
        self.play(swap(wr,ow),lift.animate.set_value(2.6),ring.animate.set_value(0.),run_time=.6,rate_func=smooth)
        lift2=lift
        bop=ValueTracker(1.)
        def globe_only():
            v=cam.basis()[0]
            g=VGroup(ball_disc(cam,Rs,op=bop.get_value(),grid=False))
            for k in range(n):
                lon=360*k/n
                pts=[Rs*sph(la,lon) for la in np.linspace(-90,90,37)]
                seg=[cam.P(p) for p in pts if np.dot(p,v)>=0]
                if len(seg)>1: g.add(VMobject(stroke_color=INK,stroke_width=5,stroke_opacity=bop.get_value()).set_points_as_corners(seg))
            return g
        self.remove(sm); gm=always_redraw(globe_only); self.add(gm)
        self.at(cue('s2c','Peel')-.1)
        self.play(cam.az.animate.set_value(-45.),run_time=.9,rate_func=smooth); self.hit('swipe')
        gores=VGroup(*[Polygon(*gore_shape(k,n,Rf,HX,-1.0),stroke_color=INK,stroke_width=4,fill_color=(TEAL if k%2 else '#3DB7B4'),fill_opacity=1) for k in range(n)])
        fl=hl(head('lay it flat:',96),head('strips',108,TEAL),minor=True)
        self.at(cue('s2c','flat')-.15)
        self.play(bop.animate.set_value(0.),LaggedStart(*[FadeIn(g_,scale=.4,shift=UP*.2) for g_ in gores],lag_ratio=.08),swap(ow,fl),run_time=1.0); self.hit('whoosh')
        for k in range(n): self.hit('tick',self.t-.9+.1*k)
        self.remove(gm)
        # gaps between the strips (top and bottom triangles-ish)
        gaps=VGroup()
        for k in range(n-1):
            a=gore_shape(k,n,Rf,HX,-1.0); b=gore_shape(k+1,n,Rf,HX,-1.0)
            ra=a[41:][::-1]; lb=b[:41]
            for half in (slice(21,41),slice(0,21)):
                up=[ra[i] for i in range(41)][half]; lo=[lb[i] for i in range(41)][half]
                gaps.add(Polygon(*up,*lo[::-1],stroke_width=0,fill_color=CORAL,fill_opacity=.85))
        gp=hl(head('with',96),head('gaps',112,CORAL),head('between them',96))
        self.at(cue('s2c','gaps')-.12)
        self.play(FadeIn(gaps),swap(fl,gp,'scale'),run_time=.4); self.hit('stamp')
        # globe makers
        gl=hl(head('globe makers:',96),head('500 years',108,GOLD))
        prints=VGroup(*[VGroup(*[Line(gore_shape(k,n,Rf,HX,-1.0)[i],gore_shape(k,n,Rf,HX,-1.0)[81-i],color=INK,stroke_width=1.5,stroke_opacity=.45) for i in range(5,40,6)]) for k in range(n)])
        self.at(cue('s2c2','Globe')-.05)
        self.play(swap(gp,gl),FadeIn(prints),gaps.animate.set_opacity(.35),run_time=.5); self.hit('swipe')
        self.play(gores.animate.shift(UP*.15),prints.animate.shift(UP*.15),gaps.animate.shift(UP*.15),rate_func=there_and_back,run_time=1.0)
        gb=hl(head('flat strips,',96),head('glued on by hand',100,TEAL),minor=True)
        self.at(cue('s2c2','Flat strips')-.1)
        self.play(swap(gl,gb),run_time=.36)
        self.at(cue('s2c2','glued')-.15)
        self.play(*[g_.animate.stretch(0.92,0).shift(DOWN*.05) for g_ in gores],rate_func=there_and_back,run_time=.9); self.hit('click')
        # 'Too much paper one way. Too little skin the other. Something about a ball doesn't add up.'
        Lc=np.array([-3.4,-.9,0]); Rc=np.array([3.9,-.9,0])
        cam.cx.set_value(Lc[0]); cam.cy.set_value(Lc[1]); cam.k.set_value(.95); lift.set_value(0.); bop.set_value(1.)
        tmL=hl(head('too much paper',100,CORAL),minor=True)
        self.at(on('s2d',0)-.08)
        self.add(sm); pop.set_value(0.)
        self.play(VGroup(gores,prints,gaps).animate.scale(.72).move_to(Rc),pop.animate.set_value(1.),swap(gb,tmL),run_time=.5); self.hit('stamp')
        tl_=hl(head('too much paper',96,CORAL),tex(r'\leftrightarrow',104),head('too little skin',96,GOLD))
        self.at(on('s2d',2)-.08)
        self.play(FadeOut(tmL,run_time=.1),FadeIn(tl_,run_time=.25),gaps.animate.set_opacity(.9),run_time=.35); self.hit('stamp')
        q=hl(head("doesn't add up",108,CORAL),tex('?',116,CORAL))
        self.at(on('s2d',3)-.06)
        self.play(swap(tl_,q,'scale'),self.delta.surprised(),run_time=.36); self.hit('stamp')
        self.play(cam.az.animate.set_value(-50.),run_time=.9,rate_func=there_and_back)
        self.at(self.T1-.5)
        self.play(FadeOut(VGroup(gores,prints,gaps,q)),FadeOut(static(sm)),self.delta.smile(),run_time=.4)
        self.finish()


# ======================================================================= THE PIZZA TEASE
PL=3.6; PW=2.6


def pizza_xy(ns=18,nt=10):
    s=np.linspace(0,1,ns+1); t=np.linspace(-1,1,nt+1)
    S,T=np.meshgrid(s,t,indexing='ij')
    return np.stack([S*PL,T*(PW/2*(1-S)+.03)],-1)


PEPS=[(.28,-.42),(.3,.42),(.55,0.),(.75,-.1),(.15,0.)]


def pizza_points(XY,kd,kc):
    P=curl_across(XY,kc) if abs(kc)>1e-4 else bend_along(XY,kd)
    if abs(kc)>1e-4 and abs(kd)>1e-4:      # mid-transition: blend (visual only, kept brief)
        P=(curl_across(XY,kc)+bend_along(XY,kd))-np.stack([XY[...,0],XY[...,1],0*XY[...,0]],-1)
    return P


class PizzaRig:
    def __init__(s,cam):
        s.cam=cam; s.kd=ValueTracker(0.); s.kc=ValueTracker(0.); s.op=ValueTracker(1.)
        s.XY=pizza_xy()
    def mob(s):
        o=s.op.get_value()
        if o<.01: return VMobject()
        P=pizza_points(s.XY,s.kd.get_value(),s.kc.get_value())
        extra=[]
        b=s.cam.basis(); v=b[0]
        for (ss,tt) in PEPS:
            ph=np.linspace(0,2*np.pi,16)
            x=ss*PL+.2*np.cos(ph); y=tt*(PW/2*(1-ss))+.2*np.sin(ph)
            Q=pizza_points(np.stack([x,y],-1)[None],s.kd.get_value(),s.kc.get_value())[0]+np.array([0,0,.01])
            n_=np.cross(Q[4]-Q[0],Q[8]-Q[0])
            if np.dot(n_,v)<0: continue
            extra.append((float(np.mean(Q@v))+.002,Polygon(*[s.cam.P(q,b) for q in Q],stroke_color='#B8483F',stroke_width=1.5,fill_color=CORAL,fill_opacity=o,stroke_opacity=o)))
        return draw_mesh(s.cam,P,lambda i,j: '#C9862E' if i<2 else YELLOW,back='#E9B85A',grid=None,outline_w=4,opacity=o,extra=extra)


def pin_card(clk=None):
    camp=Cam(el=55,az=-60,scale=.42,cx=-6.15,cy=2.55)
    pr=PizzaRig(camp); pr.kc.set_value(1.3)
    box=RoundedRectangle(width=2.6,height=1.7,corner_radius=.15,stroke_color=INK,stroke_width=4,fill_color=PAPER,fill_opacity=1).move_to([-6.25,2.55,0])
    return VGroup(box,pr.mob(),head('later',40,CORAL).move_to([-6.25,1.9,0]))


class Tease(Chapter):
    CH='tease'

    def construct(self):
        self.setup_chapter()
        card=number_card(); self.add(card)
        cam=Cam(el=24,az=-72,scale=1.55,cx=-2.2,cy=-.1)
        pr=PizzaRig(cam); pr.op.set_value(0.)
        pm=always_redraw(pr.mob); self.add(pm)
        dt=hl(head('quick detour:',96),head('pizza',108,GOLD))
        self.play(pr.op.animate.set_value(1.),FadeIn(dt,shift=UP*.3),run_time=.5); self.hit('swipe')
        self.play(self.delta.arm_to(cam.P(np.array([0,0,0]))),run_time=.3)
        fs=hl(head('a floppy slice',100),head('droops',108,CORAL),minor=True)
        self.at(cue('t1','floppy')-.1)
        self.play(swap(dt,fs),pr.kd.animate.set_value(.4),run_time=.9,rate_func=smooth); self.hit('whoosh')
        self.play(pr.kd.animate.set_value(.34),run_time=.4,rate_func=there_and_back)
        # 'Curl it across the middle, and suddenly the tip stands straight.'
        ca=hl(head('curl it',100),head('across',108,TEAL),minor=True)
        self.at(on('t2',0)-.06)
        self.play(swap(fs,ca),run_time=.36)
        self.play(pr.kd.animate.set_value(0.),pr.kc.animate.set_value(1.25),cam.az.animate.set_value(-62.),run_time=1.1,rate_func=smooth); self.hit('whoosh')
        ts=hl(head('the tip:',96),head('straight',108,TEAL),tex(r'\checkmark',108,TEAL))
        self.at(on('t2',1)-.06)
        self.play(swap(ca,ts,'scale'),run_time=.36); self.hit('ding'); self.reveal('chime')
        # 'That's this exact rule. Bend one way, and the other way locks.'
        er=hl(head('the same rule',104),minor=True)
        self.at(on('t3',0)-.06)
        self.play(swap(ts,er),run_time=.36); self.hit('swipe')
        mid=cam.P(np.array([PL*.45,0,.9]))
        across=CurvedArrow(mid+LEFT*.9+DOWN*.2,mid+RIGHT*.9+DOWN*.2,angle=PI*.6,color=CORAL,stroke_width=8,tip_length=.22)
        alg=Arrow(cam.P(np.array([.2,0,1.3])),cam.P(np.array([PL*.95,0,1.3])),buff=0,color=TEAL,stroke_width=9,max_tip_length_to_length_ratio=.12)
        b1=hl(head('bend one way',100,CORAL),minor=True)
        self.at(on('t3',2)-.06)
        self.play(Create(across),swap(er,b1),run_time=.45); self.hit('pop')
        lock=VGroup(RoundedRectangle(width=.42,height=.34,corner_radius=.05,color=INK,fill_color=GOLD,fill_opacity=1,stroke_width=3),
                    Arc(radius=.14,start_angle=0,angle=PI,color=INK,stroke_width=5).shift(UP*.17)).move_to(alg.get_end()+UP*.55)
        b2=hl(head('bend one way,',96,CORAL),head('the other locks',100,TEAL))
        self.at(on('t3',3)-.06)
        self.play(GrowArrow(alg),FadeIn(lock,scale=1.5),swap(b1,b2),run_time=.45); self.hit('stamp'); self.hit('click',self.t+.1)
        # 'Keep that slice in mind. We'll come back to it right after the ball.'
        km=hl(head('keep it in mind',100,GOLD),minor=True)
        self.at(on('t3',4)-.06)
        self.play(swap(b2,km),FadeOut(VGroup(across,alg,lock)),self.delta.arm_rest(),run_time=.4); self.hit('swipe')
        pc=pin_card()
        self.at(on('t3',6)-.06)
        ab=hl(head('back to it',96),head('after the ball',104,CORAL))
        self.play(cam.cx.animate.set_value(-6.25),cam.cy.animate.set_value(2.55),cam.k.animate.set_value(.42),cam.el.animate.set_value(55.),cam.az.animate.set_value(-60.),
                  swap(km,ab),run_time=.8,rate_func=smooth)
        self.add(pc); self.remove(pm); self.hit('pop')
        self.play(pc.animate(rate_func=there_and_back).scale(1.1),run_time=.6)
        self.at(self.T1-.4)
        self.play(FadeOut(ab),run_time=.3)
        self.finish()


# ======================================================================= THE STRING-CIRCLE TEST
RB=1.7; RSTR=np.pi*RB/2; DS=.8; CX0=-.4; CY0=.35
BAR_X0=-4.4; BAR_L=5.2
BARS={'paper':(-2.85,INK,1.),'can':(-3.22,TEAL,1.),'ball':(-3.59,CORAL,2/np.pi),'saddle':(-3.96,GOLD,None)}
SAD_A=2.5
_SAD=None
def saddle_circle():
    global _SAD
    if _SAD is None: _SAD=saddle_geodesic_circle(SAD_A,RSTR,n=120,steps=250)
    return _SAD


def bar(name,frac,label):
    y,col,_=BARS[name]
    lab=head(label,46).move_to([BAR_X0-.18,y,0],aligned_edge=RIGHT)
    rect=Rectangle(width=max(1e-3,BAR_L*frac),height=.26,stroke_width=0,fill_color=col,fill_opacity=1).move_to([BAR_X0,y,0],aligned_edge=LEFT)
    return VGroup(lab,rect)


def ref_line():
    return DashedLine([BAR_X0+BAR_L,-2.65,0],[BAR_X0+BAR_L,-4.15,0],color=INK,stroke_width=3,dash_length=.1)


def front_poly(cam,pts,col,w,op=1.,center=np.zeros(3)):
    b=cam.basis(); v=b[0]; out=VGroup(); seg=[]
    for p in pts:
        if np.dot(p-center,v)>=-1e-9: seg.append(cam.P(p,b))
        else:
            if len(seg)>1: out.add(VMobject(stroke_color=col,stroke_width=w,stroke_opacity=op).set_points_as_corners(seg))
            seg=[]
    if len(seg)>1: out.add(VMobject(stroke_color=col,stroke_width=w,stroke_opacity=op).set_points_as_corners(seg))
    return out


class Circle_(Chapter):
    CH='circle'

    def construct(self):
        self.setup_chapter()
        card=number_card(); pin=pin_card(); self.add(card,pin)
        # ---------------- paper: 2 pi r ----------------
        C0=np.array([CX0,CY0,0])
        paper=Rectangle(width=6.6,height=5.2,stroke_color=INK,stroke_width=5,fill_color=PAPER,fill_opacity=1).move_to(C0)
        pgrid=VGroup(*[Line(C0+np.array([x,-2.6,0]),C0+np.array([x,2.6,0]),color=INK,stroke_width=1.2,stroke_opacity=.25) for x in np.arange(-3.3+.55,3.3,.55)],
                     *[Line(C0+np.array([-3.3,y,0]),C0+np.array([3.3,y,0]),color=INK,stroke_width=1.2,stroke_opacity=.25) for y in np.arange(-2.6+.55,2.6,.55)])
        th=ValueTracker(0.)
        rr=RSTR*DS
        string=always_redraw(lambda: Line(C0,C0+rr*np.array([np.cos(th.get_value()),np.sin(th.get_value()),0]),color=GOLD,stroke_width=8))
        trace=always_redraw(lambda: Arc(radius=rr,start_angle=0,angle=max(1e-3,th.get_value()),arc_center=C0,color=CORAL,stroke_width=9))
        pinD=Dot(C0,radius=.12,color=INK)
        tst=hl(head('the string test',104,GOLD))
        self.play(FadeIn(VGroup(paper,pgrid)),FadeIn(tst,shift=UP*.3),run_time=.5); self.hit('swipe')
        self.at(cue('c1','Pin')-.1)
        self.add(trace,string,pinD)
        self.play(FadeIn(pinD,scale=2),Create(string),run_time=.35); self.hit('click')
        self.at(cue('c1','swing')-.15)
        self.hit('whoosh')
        self.play(th.animate.set_value(TAU),run_time=.95,rate_func=smooth); self.hit('ding')
        rl=tex('r',80,GOLD).move_to(C0+rr*np.array([.5,.12,0])+UP*.3)
        sl=hl(head('a string of length',92),tex('r',112,GOLD),minor=True)
        self.at(on('c2',1)-.06)
        self.play(swap(tst,sl),FadeIn(rl,scale=1.5),run_time=.36); self.hit('pop')
        b1=bar('paper',1.,'paper'); refl=ref_line()
        tpr=tex(r'2\pi r',46,INK).next_to(b1[1],RIGHT,buff=.15)
        fo=hl(head('circle',92,CORAL),tex('=',104),tex(r'2\pi r',116,INK))
        self.at(cue('c2','two pi')-.12)
        self.play(swap(sl,fo),FadeIn(b1[0]),GrowFromEdge(b1[1],LEFT),Create(refl),run_time=.5); self.hit('stamp')
        self.play(FadeIn(tpr),run_time=.2)
        self.at(on('c2',2)-.05)
        self.play(Circumscribe(fo,color=YELLOW,buff=.12),run_time=.8)
        # ---------------- the can: 2 pi r again, exactly ----------------
        Rc=2.0; Hc=2*RSTR+.7
        UVc=sheet_grid(2*np.pi*Rc,Hc,36,6)
        camc=Cam(el=10,az=-90,scale=DS,cx=CX0,cy=CY0-.15)
        th2=ValueTracker(0.); cop=ValueTracker(0.)
        circ_uv=lambda a: np.stack([RSTR*np.cos(np.linspace(0,a,90)),RSTR*np.sin(np.linspace(0,a,90))],-1)[None]
        def canm():
            o=cop.get_value()
            if o<.01: return VMobject()
            P=roll(UVc,1.,Rc)-np.array([0,Rc,0])
            g=VGroup(draw_mesh(camc,P,TEAL,back='#BFE3E0',grid=(3,1),grid_op=.4,outline_w=4,opacity=o))
            a=th2.get_value()
            if a>1e-3:
                Q=roll(circ_uv(a),1.,Rc)[0]-np.array([0,Rc,0])
                g.add(front_poly(camc,Q,CORAL,9,o))
                tip=Q[-1]; g.add(Line(camc.P(np.array([0,-Rc,0])),camc.P(tip),color=GOLD,stroke_width=7,stroke_opacity=o if np.dot(tip,camc.basis()[0])>=0 else 0))
            return g
        cm=always_redraw(canm)
        self.at(on('c3',0)-.06)
        self.add(cm)
        cn=hl(head('same string,',92),head('on the can',104,TEAL),minor=True)
        self.play(FadeOut(VGroup(paper,pgrid,rl,pinD)),FadeOut(static(trace,string)),cop.animate.set_value(1.),swap(fo,cn),run_time=.5); self.hit('swipe')
        self.hit('whoosh')
        self.play(th2.animate.set_value(TAU),run_time=1.0,rate_func=smooth)
        b2=bar('can',1.,'can')
        t2=tex(r'2\pi r',46,TEAL).next_to(b2[1],RIGHT,buff=.15)
        again=hl(head('can',96,TEAL),tex('=',104),tex(r'2\pi r',116,TEAL),minor=True)
        self.at(on('c3',1)-.06)
        self.play(swap(cn,again),FadeIn(b2[0]),GrowFromEdge(b2[1],LEFT),run_time=.45); self.hit('stamp')
        self.play(FadeIn(t2),run_time=.2)
        ex=hl(head('exactly',108,TEAL),tex(r'\checkmark',112,TEAL),minor=True)
        self.at(on('c3',2)-.06)
        self.play(swap(again,ex,'scale'),run_time=.36); self.hit('ding'); self.reveal('chime')
        sf=hl(head('the can is',92),head('secretly flat',108,TEAL))
        self.at(on('c3',4)-.06)
        self.play(swap(ex,sf),camc.az.animate.set_value(-62.),run_time=.8,rate_func=smooth); self.hit('stamp')
        self.play(camc.az.animate.set_value(-90.),run_time=.8,rate_func=smooth)
        # ---------------- guess first ----------------
        camb=Cam(el=32,az=-60,scale=1.0,cx=CX0,cy=CY0-.7)
        bop=ValueTracker(0.); th3=ValueTracker(0.)
        N=np.array([0,0,RB])
        def ballm():
            o=bop.get_value()
            if o<.01: return VMobject()
            g=VGroup(ball_disc(camb,RB,op=o))
            lam=np.degrees(th3.get_value())
            if th3.get_value()>1e-3:
                eq=[RB*sph(0,l) for l in np.linspace(0,lam,int(4+lam/2))]
                g.add(front_poly(camb,eq,CORAL,9,o))
            mer=[RB*sph(la,lam) for la in np.linspace(90,0,30)]
            g.add(front_poly(camb,mer,GOLD,7,o)); g.add(Dot(camb.P(N),radius=.1,color=INK,fill_opacity=o))
            return g
        bm=always_redraw(ballm)
        gs=hl(head('guess:',96),head('on the ball?',104,CORAL))
        self.at(cue('c3b')+.02)
        self.add(bm)
        self.play(cop.animate.set_value(0.),bop.animate.set_value(1.),swap(sf,gs),run_time=.5); self.hit('swipe')
        chips=VGroup(*[VGroup(RoundedRectangle(width=2.1,height=.75,corner_radius=.2,stroke_color=col,stroke_width=4,fill_color=PAPER,fill_opacity=1),head(t_,52,col)) for t_,col in (('longer',GOLD),('shorter',CORAL),('same',TEAL))]).arrange(DOWN,buff=.22).move_to([4.6,-.4,0])
        for c_ in chips: c_[1].move_to(c_[0])
        self.remove(cm)
        self.at(cue('c3b','Longer')-.1)
        self.play(LaggedStart(*[FadeIn(c_,scale=1.3) for c_ in chips],lag_ratio=.35),run_time=1.0)
        for k in range(3): self.hit('pop',self.t-.9+.33*k)
        self.play(self.delta.arm_to(self.delta.get_top()+UP*.6+RIGHT*.3),run_time=.3)
        # ---------------- the ball: short ----------------
        self.at(on('c4',0)-.06)
        self.hit('whoosh')
        self.play(th3.animate.set_value(TAU),self.delta.arm_rest(),run_time=1.05,rate_func=smooth)
        b3=bar('ball',2/np.pi,'ball')
        sh=hl(head('the ball:',96),head('shorter',110,CORAL),minor=True)
        self.at(on('c4',1)-.06)
        self.play(swap(gs,sh,'scale'),chips[1].animate.scale(1.12),chips[0].animate.set_opacity(.25),chips[2].animate.set_opacity(.25),
                  FadeIn(b3[0]),GrowFromEdge(b3[1],LEFT),run_time=.45); self.hit('stamp')
        miss=DashedVMobject(Rectangle(width=BAR_L*(1-2/np.pi),height=.26,stroke_color=CORAL,stroke_width=3).move_to([BAR_X0+BAR_L*2/np.pi,BARS['ball'][0],0],aligned_edge=LEFT),num_dashes=14)
        th_=hl(head('about',96),tex(r'\tfrac13',116,CORAL),head('short',104,CORAL))
        self.at(cue('c4','third')-.15)
        self.play(swap(sh,th_),Create(miss),run_time=.45); self.hit('stamp'); self.reveal('low')
        # ---------------- that's the wrinkles ----------------
        rho=np.linspace(0,RSTR,9); ph=np.linspace(0,2*np.pi,49)
        RH,PH=np.meshgrid(rho,ph,indexing='ij'); UVd=np.stack([RH*np.cos(PH),RH*np.sin(PH)],-1)
        dpress=ValueTracker(0.); dpleat=ValueTracker(0.); dop=ValueTracker(0.)
        def diskm():
            o=dop.get_value()
            if o<.01: return VMobject()
            v=camb.basis()[0]
            P=drape(UVd,RB,dpress.get_value(),dpleat.get_value(),N=12)+np.array([0,0,(1-dpress.get_value())*.5])
            return draw_mesh(camb,P,PAPER,back='#E8E1D0',grid=(2,6),grid_op=.4,outline_w=4,opacity=o,cull=lambda p: np.dot(unit(p),v)<0 and dpress.get_value()>.5)
        dm=always_redraw(diskm)
        wk=hl(head("that's",96),head('the wrinkles',108,CORAL),minor=True)
        self.at(cue('c5')+.02)
        self.add(dm)
        self.play(FadeOut(chips),dop.animate.set_value(1.),swap(th_,wk),run_time=.45); self.hit('swipe')
        self.play(dpress.animate.set_value(1.),run_time=.6,rate_func=smooth)
        pb=hl(head('paper brings',92),tex(r'2\pi r',112,INK),head('of edge',92),minor=True)
        self.at(cue('c5','Paper brings')-.1)
        self.play(swap(wk,pb),dpleat.animate.set_value(.6),Indicate(b1[1],color=INK,scale_factor=1.05),run_time=.6); self.hit('pop')
        rm=hl(head('the ball has',92),head('room for less',104,CORAL))
        self.at(cue('c5','room for less')-.12)
        self.play(swap(pb,rm),dpleat.animate.set_value(1.),Indicate(b3[1],color=CORAL,scale_factor=1.08),run_time=.6); self.hit('tear')
        # ---------------- the saddle: too long ----------------
        Pc,Cc=saddle_circle()
        ratio=Cc/(2*np.pi*RSTR)
        cams=Cam(el=24,az=-66,scale=.95,cx=CX0,cy=.18)
        sop=ValueTracker(0.); th4=ValueTracker(0.)
        rho2=np.linspace(0,2.95,10); ph2=np.linspace(0,2*np.pi,49)
        RH2,PH2=np.meshgrid(rho2,ph2,indexing='ij')
        PS=np.stack([RH2*np.cos(PH2),RH2*np.sin(PH2),saddle_z(RH2*np.cos(PH2),RH2*np.sin(PH2),SAD_A)],-1)
        def saddlem():
            o=sop.get_value()
            if o<.01: return VMobject()
            g=VGroup(draw_mesh(cams,PS,GOLD,back='#F6DE8C',grid=(3,6),grid_op=.35,outline_w=4,opacity=o))
            n_=int(len(Pc)*th4.get_value()/TAU)
            if n_>1:
                v=cams.basis()[0]; pts=list(Pc[:n_+1])+([Pc[0]] if n_>=len(Pc) else [])
                for p0,p1 in zip(pts,pts[1:]):
                    vis=np.dot(np.array([-p0[0]/SAD_A,p0[1]/SAD_A,1.]),v)>0
                    g.add(Line(cams.P(p0+np.array([0,0,.02])),cams.P(p1+np.array([0,0,.02])),color=CORAL,stroke_width=9 if vis else 3,stroke_opacity=o*(1 if vis else .35)))
            return g
        sm_=always_redraw(saddlem)
        sd=hl(head('a saddle,',96),head('like a chip',104,GOLD))
        self.at(cue('c6','saddle')-.15)
        self.add(sm_)
        self.play(FadeOut(static(dm,bm)),sop.animate.set_value(1.),swap(rm,sd),run_time=.5); self.hit('swipe')
        self.hit('whoosh')
        self.play(th4.animate.set_value(TAU),cams.az.animate.set_value(-80.),run_time=1.0,rate_func=smooth)
        b4=bar('saddle',ratio,'saddle')
        tl=hl(head('saddle:',96),head('too long',110,GOLD))
        self.at(cue('c6','too long')-.12)
        self.play(swap(sd,tl,'scale'),FadeIn(b4[0]),GrowFromEdge(b4[1],LEFT),run_time=.45); self.hit('stamp'); self.reveal('low')
        tears=VGroup(*[VMobject(stroke_color=CORAL,stroke_width=6).set_points_as_corners([cams.P(Pc[i]*s_) for s_ in (1.0,1.06,1.0,1.08,1.02)]) for i in range(0,120,20)])
        st_=hl(head('paper must',92),head('stretch',104,CORAL),head('or',92),head('tear',104,CORAL),minor=True)
        self.at(cue('c6','stretch')-.12)
        self.play(swap(tl,st_),Create(tears),run_time=.45); self.hit('tear')
        self.at(self.T1-.45)
        self.play(FadeOut(VGroup(tears,st_)),FadeOut(static(sm_)),run_time=.35)
        self.finish()


# ======================================================================= THE ONE NUMBER: curvature
GREEN='#56B881'


def bars_state():
    b1,b2,b3=bar('paper',1.,'paper'),bar('can',1.,'can'),bar('ball',2/np.pi,'ball')
    Pc,Cc=saddle_circle(); b4=bar('saddle',Cc/(2*np.pi*RSTR),'saddle')
    tpr=tex(r'2\pi r',46,INK).next_to(b1[1],RIGHT,buff=.15); t2=tex(r'2\pi r',46,TEAL).next_to(b2[1],RIGHT,buff=.15)
    miss=DashedVMobject(Rectangle(width=BAR_L*(1-2/np.pi),height=.26,stroke_color=CORAL,stroke_width=3).move_to([BAR_X0+BAR_L*2/np.pi,BARS['ball'][0],0],aligned_edge=LEFT),num_dashes=14)
    return VGroup(b1,b2,b3,b4,tpr,t2,miss,ref_line())


def mini_paper(c,k=.5):
    cam=Cam(el=40,az=-90,scale=k,cx=c[0],cy=c[1]); UV=sheet_grid(4,3,4,3)
    return draw_mesh(cam,np.stack([UV[...,0],UV[...,1],0*UV[...,0]],-1),PAPER,grid=(1,1),grid_op=.4,outline_w=3)
def mini_can(c,k=.5,R=1.2):
    cam=Cam(el=14,az=-90,scale=k,cx=c[0],cy=c[1]); UV=sheet_grid(2*np.pi*R,3.2,24,2)
    return draw_mesh(cam,roll(UV,1.,R)-np.array([0,R,0]),TEAL,back='#BFE3E0',grid=(4,1),grid_op=.35,outline_w=3)
def mini_ball(c,k=.5,R=1.5):
    cam=Cam(el=24,az=-60,scale=k,cx=c[0],cy=c[1]); return ball_disc(cam,R)
def mini_saddle(c,k=.5,a=SAD_A):
    cam=Cam(el=24,az=-80,scale=k,cx=c[0],cy=c[1])
    rho=np.linspace(0,2.4,7); ph=np.linspace(0,2*np.pi,37); RH,PH=np.meshgrid(rho,ph,indexing='ij')
    return draw_mesh(cam,np.stack([RH*np.cos(PH),RH*np.sin(PH),saddle_z(RH*np.cos(PH),RH*np.sin(PH),a)],-1),GOLD,back='#F6DE8C',grid=(2,6),grid_op=.3,outline_w=3)


def cyl_arrows(cam,R,H):
    around=[cam.P(np.array([R*np.sin(t),-R*np.cos(t)+0,H*.12])) for t in np.linspace(-1.0,1.0,30)]
    a=VMobject(stroke_color=CORAL,stroke_width=10).set_points_as_corners(around)
    tip=Triangle(color=CORAL,fill_opacity=1,stroke_width=0).scale(.14).move_to(around[-1]).rotate(-PI/2+np.arctan2(*(around[-1]-around[-4])[1::-1]))
    up=Arrow(cam.P(np.array([R*.55,-R*.84,-H*.35])),cam.P(np.array([R*.55,-R*.84,H*.38])),buff=0,color=TEAL,stroke_width=10,max_tip_length_to_length_ratio=.15)
    return VGroup(VGroup(a,tip),up)


class Number(Chapter):
    CH='number'

    def construct(self):
        self.setup_chapter()
        card=number_card(); pin=pin_card(); bs=bars_state()
        self.add(card,pin,bs)
        # 'So that's the number. How much a small circle falls short. Mathematicians call it curvature.'
        th=hl(head("that's",96),head('the number',108,GOLD))
        self.at(cue('n1','number')-.15)
        self.play(card.animate.scale(1.7).move_to([HX,.6,0]),FadeIn(th,shift=UP*.3),run_time=.6,rate_func=smooth); self.hit('whoosh')
        fs=hl(head('how short',96),head('a small circle falls',96,CORAL))
        self.at(cue('n1','falls short')-.15)
        self.play(swap(th,fs),Indicate(bs[2][1],color=CORAL,scale_factor=1.08),Indicate(bs[3][1],color=GOLD,scale_factor=1.06),run_time=.6); self.hit('pop')
        newtxt=head('curvature',60,TEAL).move_to(card[1].get_center()).scale(1.7)
        cv=hl(head("it's called",92),head('curvature',112,TEAL))
        self.at(cue('n1','curvature')-.15)
        old=card[1]
        self.play(old.animate.stretch(0,0),run_time=.15)
        card.remove(old); self.remove(old); card.add(newtxt)
        self.play(FadeIn(newtxt,scale=1.3),swap(fs,cv),run_time=.35); self.hit('stamp'); self.hit('ding',self.t+.05); self.reveal('chime')
        # 'Paper, zero. Can, zero. Ball, positive. Chip, negative.'
        xs=[-4.3,-1.25,1.6,4.6]; Y=-.5; KM=.64
        objs=[mini_paper((xs[0],Y),KM),mini_can((xs[1],Y-.1),KM),mini_ball((xs[2],Y),KM),mini_saddle((xs[3],Y-.1),KM)]
        badges=[tex(s_,110,c_).move_to([x,Y-2.0,0]) for s_,c_,x in (('0',TEAL,xs[0]),('0',TEAL,xs[1]),('+',CORAL,xs[2]),('-',GOLD,xs[3]))]
        names=[head(n_,56).move_to([x,Y+1.7,0]) for n_,x in zip(('paper','can','ball','chip'),xs)]
        self.at(on('n2',0)-.75)
        self.play(card.animate.scale(1/1.7).move_to([6.35,2.2,0]),FadeOut(bs),FadeOut(cv,shift=UP*.3),run_time=.3)
        for k,t_ in enumerate((on('n2',0),on('n2',1),cue('n2','Ball'),cue('n2','Chip'))):
            self.at(t_-.06)
            self.play(FadeIn(objs[k],scale=.8),FadeIn(names[k]),FadeIn(badges[k],scale=1.6),run_time=.3); self.hit('stamp')
        # 'And an ant could measure it without ever leaving the surface. Just a string, and a ruler.'
        camB=Cam(el=30,az=-60,scale=1.25,cx=HX,cy=-.6)
        R=1.7; ang_=ValueTracker(0.)
        def antm():
            g=VGroup(ball_disc(camB,R))
            a=ang_.get_value()
            lat=62
            ring=[R*sph(lat,l) for l in np.linspace(0,np.degrees(a),max(3,int(np.degrees(a)/4)))]
            if a>1e-3: g.add(front_poly(camB,ring,CORAL,7))
            p=camB.P(R*sph(lat,np.degrees(a))); top=camB.P(R*sph(90,0))
            g.add(Line(top,p,color=GOLD,stroke_width=4),Dot(top,radius=.07,color=INK),ant(1.4).move_to(p))
            return g
        am=always_redraw(antm)
        an=hl(head('an ant',100,INK),head('can measure it',96))
        self.at(cue('n2b','ant')-.15)
        self.play(FadeOut(VGroup(*objs,*badges,*names)),FadeIn(am),FadeIn(an,shift=UP*.3),run_time=.45); self.hit('swipe')
        ws=hl(head('without leaving',96),head('the surface',104,TEAL),minor=True)
        self.at(cue('n2b','without')-.1)
        self.play(swap(an,ws),ang_.animate.set_value(TAU*.8),run_time=1.4,rate_func=smooth); self.hit('whoosh')
        ruler=VGroup(Rectangle(width=2.2,height=.38,stroke_color=INK,stroke_width=3,fill_color=YELLOW,fill_opacity=1),
                     *[Line([-1.0+.2*i,.19,0],[-1.0+.2*i,.19-(.18 if i%5 else .28),0],color=INK,stroke_width=2) for i in range(11)]).move_to([4.6,-.2,0]).rotate(.2)
        sr=hl(head('a string',96,GOLD),head('and a ruler',96),minor=True)
        self.at(cue('n2b','string')-.15)
        self.play(swap(ws,sr),FadeIn(ruler,shift=LEFT*.3),ang_.animate.set_value(TAU),run_time=.6); self.hit('pop')
        # 'Lettuce and coral grow too much edge, so they ruffle. That's curvature below zero.'
        amp=ValueTracker(0.)
        camR=Cam(el=40,az=-70,scale=1.15,cx=HX,cy=-.7)
        rho=np.linspace(0,2.4,9); ph=np.linspace(0,2*np.pi,97); RHr,PHr=np.meshgrid(rho,ph,indexing='ij')
        def ruff():
            z=.6*amp.get_value()*(RHr/2.4)**2.5*np.sin(7*PHr)
            return draw_mesh(camR,np.stack([RHr*np.cos(PHr),RHr*np.sin(PHr),z],-1),GREEN,back='#8FD3AC',grid=(2,8),grid_op=.3,outline_w=3)
        rm=always_redraw(ruff)
        le=hl(head('lettuce, coral:',92),head('too much edge',104,GREEN))
        self.at(cue('n2c','Lettuce')-.05)
        self.play(FadeOut(VGroup(ruler)),FadeOut(static(am)),FadeIn(rm),swap(sr,le),run_time=.45); self.hit('swipe')
        self.play(amp.animate.set_value(.9),run_time=1.4,rate_func=smooth)
        ru=hl(head('so they',92),head('ruffle',112,GREEN),minor=True)
        self.at(cue('n2c','ruffle')-.15)
        self.play(swap(le,ru,'scale'),amp.animate.set_value(1.05),run_time=.4); self.hit('stamp')
        bz=hl(head('curvature',100,TEAL),tex('<',112),tex('0',116,GOLD))
        self.at(cue('n2c','below zero')-.15)
        self.play(swap(ru,bz),camR.az.animate.set_value(-40.),run_time=.6); self.hit('stamp')
        # 'And here's why the straw fooled us. This curvature multiplies two directions.'
        Rk=ValueTracker(1.5); Hc=3.6
        camK=Cam(el=14,az=-90,scale=1.05,cx=HX,cy=-.8)
        def cylm():
            R_=Rk.get_value(); UV=sheet_grid(2*np.pi*R_,Hc,30,3)
            return draw_mesh(camK,roll(UV,1.,R_)-np.array([0,R_,0]),TEAL if R_>.6 else YELLOW,back='#BFE3E0',grid=(5,1),grid_op=.35,outline_w=4)
        cy_=always_redraw(cylm)
        sf=hl(head('why the straw',96),head('fooled us',104,CORAL),minor=True)
        self.at(cue('n3','straw')-.15)
        self.play(FadeOut(static(rm)),FadeIn(cy_),swap(bz,sf),run_time=.45); self.hit('swipe')
        arr=always_redraw(lambda: cyl_arrows(camK,Rk.get_value()+.08,Hc))
        mul=hl(head('curvature',96,TEAL),tex('=',104),head('around',96,CORAL),tex(r'\times',104),head('up',100,TEAL))
        mul[4].shift(UP*(mul[2].get_bottom()[1]-mul[4][0][0].get_bottom()[1]))
        self.at(cue('n3','multiplies')-.15)
        self.add(arr)
        self.play(swap(sf,mul,'scale'),run_time=.36); self.hit('stamp')
        # 'A can curves around, but not up. Anything times zero is zero, no matter how tight the curl.'
        eq=VGroup(head('curve',100,CORAL),tex(r'\times',110),tex('0',116,TEAL),tex('=',110),tex('0',120,TEAL)).arrange(RIGHT,buff=.25)
        fit(eq).move_to([HX,HY,0])
        self.at(cue('n4','around')-.15)
        self.play(FadeOut(mul,shift=UP*.3,run_time=.14),FadeIn(eq[0],scale=1.4,run_time=.25)); self.hit('stamp')
        self.at(cue('n4','not up')-.1)
        self.play(FadeIn(eq[1:3],scale=1.4),run_time=.25); self.hit('stamp')
        self.at(on('n4',1)-.06)
        self.play(FadeIn(eq[3:],scale=1.5),run_time=.25); self.hit('stamp'); self.hit('ding',self.t+.05)
        eq2=VGroup(head('huge',100,CORAL),tex(r'\times',110),tex('0',116,TEAL),tex('=',110),tex('0',120,TEAL)).arrange(RIGHT,buff=.25)
        fit(eq2).move_to([HX,HY,0])
        self.at(on('n4',2)-.1)
        self.play(Rk.animate.set_value(.35),ReplacementTransform(eq,eq2),run_time=.8,rate_func=smooth); self.hit('whoosh'); self.reveal('chime')
        # 'A ball curves both ways at once. That's what a can never does.'
        camB2=Cam(el=24,az=-60,scale=1.3,cx=HX,cy=-.8)
        def ball2():
            g=VGroup(ball_disc(camB2,1.6))
            for pts,col in (([1.62*sph(la,-60) for la in np.linspace(-60,60,30)],GOLD),([1.62*sph(0,l) for l in np.linspace(-115,-5,30)],CORAL)):
                g.add(front_poly(camB2,pts,col,11))
                end=camB2.P(pts[-1]); prv=camB2.P(pts[-3])
                g.add(Triangle(color=col,fill_opacity=1,stroke_width=0).scale(.16).move_to(end).rotate(-PI/2+np.arctan2(*(end-prv)[1::-1])))
            return g
        b2m=always_redraw(ball2)
        eq3=hl(head('curve',100,CORAL),tex(r'\times',110),head('curve',100,GOLD),tex('>',110),tex('0',120,CORAL),buff=.25)
        self.at(on('n5',0)-.06)
        self.play(FadeOut(static(cy_,arr)),FadeIn(b2m,scale=.9),FadeOut(eq2,shift=UP*.3),run_time=.45); self.hit('swipe')
        self.at(on('n5',1)-.06)
        self.play(FadeIn(eq3,scale=1.3),run_time=.3); self.hit('stamp')
        ans=VGroup(head('what a can never does:',84),head('curve both ways at once',100,CORAL)).arrange(DOWN,buff=.1)
        fit(ans,8.3).move_to([HX,HY-.12,0])
        self.at(on('n5',2)-.06)
        self.play(swap(eq3,ans),self.delta.smile(),run_time=.4); self.hit('ding')
        self.play(camB2.az.animate.set_value(-44.),run_time=max(.3,cue('n6','triangle')-.2-self.t),rate_func=smooth)
        # 'It's the same number that makes a triangle on a ball add up to more than one eighty.'
        camG=Cam(el=22,az=45,scale=1.3,cx=HX,cy=-.8)
        N=sph(90,0); E0=sph(0,0); E90=sph(0,90)
        gball=ball_disc(camG,1.6)
        sides=VGroup(*[front_poly(camG,[1.61*unit(p_*(1-t)+q_*t) for t in np.linspace(0,1,30)],CORAL,9) for p_,q_ in ((N,E0),(E0,E90),(E90,N))])
        def corner(P,A,B,d=.28):
            ta=unit(A-np.dot(A,P)*P); tb=unit(B-np.dot(B,P)*P)
            pts=[1.615*unit(P+d*x) for x in (ta,ta+tb,tb)]
            return VMobject(stroke_color=GOLD,stroke_width=8).set_points_as_corners([camG.P(q) for q in pts])
        corners=VGroup(corner(N,E0,E90),corner(E0,E90,N),corner(E90,N,E0))
        gt=VGroup(gball,sides,corners)
        tr=hl(head('same number:',92),head('triangles',100,CORAL),tex(r'>180^\circ',112,CORAL))
        self.at(cue('n6','triangle')-.2)
        self.play(FadeOut(static(b2m)),FadeIn(gball,scale=.9),swap(ans,tr),run_time=.5); self.hit('swipe')
        self.play(LaggedStart(*[Create(s_) for s_ in sides],lag_ratio=.9),run_time=1.2); self.hit('stamp')
        for c_ in corners:
            self.play(Create(c_),run_time=.25); self.hit('tick',self.t-.2)
        self.reveal('chime',self.t-.1)
        self.at(self.T1-.5)
        self.play(FadeOut(VGroup(gt,tr)),run_time=.4)
        self.finish()


# ======================================================================= THE PIZZA, PAID OFF
class Pizza(Chapter):
    CH='pizza'

    def construct(self):
        self.setup_chapter()
        card=number_card(); card[1].become(head('curvature',60,TEAL).move_to(card[1])); pin=pin_card(); self.add(card,pin)
        cam=Cam(el=55,az=-60,scale=.42,cx=-6.15,cy=2.55)
        pr=PizzaRig(cam); pr.kc.set_value(1.3)
        pm=always_redraw(pr.mob)
        npz=hl(head('now,',96),head('the pizza',108,GOLD))
        self.add(pm); self.remove(pin)
        self.play(cam.cx.animate.set_value(-2.0),cam.cy.animate.set_value(-.3),cam.k.animate.set_value(1.55),cam.el.animate.set_value(30.),cam.az.animate.set_value(-70.),
                  pr.kc.animate.set_value(0.),FadeIn(npz,shift=UP*.3),run_time=.9,rate_func=smooth); self.hit('whoosh')
        z0=VGroup(head('curvature',54,TEAL),tex('0',100,TEAL)).arrange(RIGHT,buff=.2).move_to([-5.0,1.5,0])
        fz=hl(head('a flat slice:',96),head('zero',108,TEAL),minor=True)
        self.at(cue('z2','starts at zero')-.12)
        self.play(swap(npz,fz),FadeIn(z0,scale=1.3),run_time=.4); self.hit('stamp')
        self.at(on('z2',2)-.06)
        self.hit('whoosh')
        self.play(pr.kd.animate.set_value(.4),run_time=.7,rate_func=smooth)
        self.play(Indicate(z0[1],color=TEAL,scale_factor=1.3),run_time=.5)
        nc=hl(head('bending',96),head("can't change it",104,CORAL))
        self.at(cue('z2','never change')-.15)
        self.play(swap(fz,nc),pr.kd.animate.set_value(0.),run_time=.6,rate_func=smooth); self.hit('stamp')
        self.play(pr.kd.animate.set_value(.3),run_time=.6,rate_func=there_and_back)
        gs=hl(head('Gauss',104,GOLD),head('proved it',96),minor=True)
        self.at(on('z2',3)-.06)
        self.play(swap(nc,gs),run_time=.36); self.hit('swipe')
        rt=VGroup(VGroup(head('the',92),head('remarkable theorem',104,GOLD)).arrange(RIGHT,buff=.25),head('(Theorema Egregium, 1827)',52,INK)).arrange(DOWN,buff=.08)
        fit(rt).move_to([HX,HY-.1,0])
        self.at(on('z2',6)-.06)
        self.play(swap(gs,rt,'scale'),run_time=.4); self.hit('stamp'); self.hit('ding',self.t+.05)
        # 'So curl the slice across, and that direction curves. The other one has to stay at zero. Straight. No droop.'
        cu=hl(head('curl it',96),head('across',108,CORAL),minor=True)
        self.at(on('z3',0)-.06)
        self.play(swap(rt,cu),pr.kc.animate.set_value(1.25),cam.az.animate.set_value(-62.),run_time=1.0,rate_func=smooth); self.hit('whoosh')
        mid=cam.P(np.array([PL*.42,0,.95]))
        across=CurvedArrow(mid+LEFT*1.0+DOWN*.2,mid+RIGHT*1.0+DOWN*.2,angle=PI*.6,color=CORAL,stroke_width=9,tip_length=.24)
        eq=VGroup(head('curve',100,CORAL),tex(r'\times',110),tex('0',116,TEAL),tex('=',110),tex('0',120,TEAL)).arrange(RIGHT,buff=.25)
        fit(eq).move_to([HX,HY,0])
        self.at(on('z3',1)-.06)
        self.play(Create(across),FadeOut(cu,shift=UP*.3,run_time=.14),FadeIn(eq[0],scale=1.4,run_time=.25),run_time=.4); self.hit('stamp')
        alg=Arrow(cam.P(np.array([.15,0,1.35])),cam.P(np.array([PL*.98,0,1.35])),buff=0,color=TEAL,stroke_width=10,max_tip_length_to_length_ratio=.12)
        self.at(on('z3',2)-.06)
        self.play(GrowArrow(alg),FadeIn(eq[1:3],scale=1.4),run_time=.4); self.hit('stamp')
        self.play(FadeIn(eq[3:],scale=1.4),run_time=.3)
        st=hl(head('straight',108,TEAL),tex(r'\checkmark',112,TEAL),minor=True)
        self.at(on('z3',3)-.06)
        self.play(swap(eq,st,'scale'),run_time=.36); self.hit('stamp')
        nd=hl(head('no droop',112,TEAL))
        self.at(on('z3',4)-.06)
        self.play(swap(st,nd),pr.kd.animate(rate_func=there_and_back).set_value(.05),run_time=.5); self.hit('ding'); self.reveal('chime')
        # 'It's the same trick in a tape measure, a page you hold curled at the edge, and a corrugated roof.'
        xs=[-4.3,.6,5.0]; Y=-.5
        def tape(c):
            camT=Cam(el=22,az=-70,scale=.82,cx=c[0],cy=c[1]); XY=np.stack(np.meshgrid(np.linspace(0,4.6,18),np.linspace(-.45,.45,7),indexing='ij'),-1)
            case=RoundedRectangle(width=1.9,height=1.8,corner_radius=.3,stroke_color=INK,stroke_width=4,fill_color=CORAL,fill_opacity=1).move_to(camT.P(np.array([-.6,0,0])))
            return VGroup(case,draw_mesh(camT,curl_across(XY,1.6),YELLOW,back='#F6DE8C',grid=(2,6),grid_op=.6,outline_w=3))
        def page(c):
            camP=Cam(el=24,az=-65,scale=.85,cx=c[0],cy=c[1]); XY=np.stack(np.meshgrid(np.linspace(0,3.4,12),np.linspace(-1.3,1.3,10),indexing='ij'),-1)
            return draw_mesh(camP,curl_across(XY,.9),PAPER,back='#E8E1D0',grid=(3,3),grid_op=.35,outline_w=3)
        def roof(c):
            camR=Cam(el=28,az=-60,scale=.85,cx=c[0],cy=c[1])
            X,Yy=np.meshgrid(np.linspace(-1.7,1.7,8),np.linspace(-1.6,1.6,35),indexing='ij')
            return draw_mesh(camR,np.stack([X,Yy,.18*np.sin(7*Yy)],-1),'#9FB3C8',back='#7F93A8',grid=None,outline_w=3)
        items=[tape((xs[0],Y)),page((xs[1],Y)),roof((xs[2],Y))]
        for it,x in zip(items,xs): it.move_to([x,Y,0])
        labs=[head(t_,60).move_to([x,Y-2.1,0]) for t_,x in zip(('tape measure','curled page','corrugated roof'),xs)]
        tr=hl(head('the same trick',104,GOLD),minor=True)
        self.at(on('z4',0)-.06)
        self.play(swap(nd,tr),FadeOut(VGroup(across,alg)),FadeOut(static(pm)),FadeOut(z0),run_time=.45); self.hit('swipe')
        for k,t_ in enumerate((cue('z4','tape'),on('z4',1),on('z4',3))):
            self.at(t_-.1)
            self.play(FadeIn(items[k],scale=.8),FadeIn(labs[k]),run_time=.35); self.hit('pop')
        ca=hl(head('curve it across,',96,CORAL),head('stiff along',104,TEAL))
        self.at(on('z4',5)-.06)
        self.play(swap(tr,ca),run_time=.4); self.hit('stamp')
        self.at(self.T1-.5)
        self.play(FadeOut(VGroup(*items,*labs,ca)),run_time=.4)
        self.finish()


# ======================================================================= MAPS + CLOSE
from geo import AFRICA, GREENLAND, MADAGASCAR  # noqa: E402

MAP_C=np.array([.4,-.6,0]); LON0=-15.


def merc(lat,lon,s=1.75):
    la=np.radians(np.clip(lat,-84,84)); return MAP_C+s*np.array([np.radians(lon-LON0),np.log(np.tan(np.pi/4+la/2))-.9,0])
def sinu(lat,lon,s=1.75):
    la=np.radians(lat); return MAP_C+s*np.array([np.radians(lon-LON0)*np.cos(la),la-.75,0])


def dens(poly,n=6):
    out=[]
    for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]):
        for t in np.linspace(0,1,n,endpoint=False): out.append((a+(c-a)*t,b+(d-b)*t))
    return out


def land(poly,proj,col):
    return Polygon(*[proj(a,b) for a,b in dens(poly)],stroke_color=INK,stroke_width=3,fill_color=col,fill_opacity=1)


def graticule(proj,op=.35):
    g=VGroup()
    for lon in range(-80,61,20): g.add(VMobject(stroke_color=INK,stroke_width=1.5,stroke_opacity=op).set_points_as_corners([proj(la,lon) for la in np.linspace(-40,84,40)]))
    for lat in range(-40,81,20): g.add(VMobject(stroke_color=INK,stroke_width=1.5,stroke_opacity=op).set_points_as_corners([proj(lat,lo) for lo in np.linspace(-80,60,40)]))
    return g


def tissot(lat,lon,proj,rdeg=6.):
    pts=[]
    for a in np.linspace(0,2*np.pi,40):
        # small circle of angular radius rdeg on the globe
        c=sph(lat,lon); e=unit(np.cross([0,0,1],c)); n=np.cross(c,e)
        p=np.cos(np.radians(rdeg))*c+np.sin(np.radians(rdeg))*(np.cos(a)*e+np.sin(a)*n)
        pts.append(proj(np.degrees(np.arcsin(p[2])),np.degrees(np.arctan2(p[1],p[0]))))
    return Polygon(*pts,stroke_color=CORAL,stroke_width=3,fill_color=CORAL,fill_opacity=.55)


class Maps(Chapter):
    CH='maps'

    def construct(self):
        self.setup_chapter()
        card=number_card(); card[1].become(head('curvature',60,TEAL).move_to(card[1])); self.add(card)
        # 'And it's why every flat map of the Earth is wrong.'
        camG=Cam(el=20,az=-25,scale=1.1,cx=-2.6,cy=-.6)
        def globe():
            g=VGroup(ball_disc(camG,1.8))
            v=camG.basis()[0]
            for poly,col in ((AFRICA,GOLD),(MADAGASCAR,GOLD),(GREENLAND,TEAL)):
                pts=[1.8*sph(a,b) for a,b in dens(poly)]
                if all(np.dot(p,v)>0 for p in pts): g.add(Polygon(*[camG.P(p) for p in pts],stroke_color=INK,stroke_width=3,fill_color=col,fill_opacity=1))
            return g
        gl=globe()
        flat=VGroup(Rectangle(width=3.6,height=2.6,stroke_color=INK,stroke_width=5,fill_color=PAPER,fill_opacity=1),graticule(lambda la,lo: np.array([lo/40,la/50,0]),.3)).move_to([3.4,-.6,0])
        wrong=hl(head('every flat map',96),head('is wrong',108,CORAL))
        self.play(FadeIn(gl,scale=.9),FadeIn(flat,scale=.9),FadeIn(wrong,shift=UP*.3),run_time=.6); self.hit('swipe')
        xm=tex(r'\times',140,CORAL).move_to(flat.get_center())
        self.at(cue('m1','every flat map')+.6)
        self.play(FadeIn(xm,scale=1.6),run_time=.25); self.hit('stamp')
        # 'The Earth is a ball. Paper is zero. No flat map can keep every distance.'
        bp=tex('+',120,CORAL).move_to([-2.6,1.75,0]); pz=tex('0',120,TEAL).move_to([3.4,1.75,0]); ne=tex(r'\neq',130).move_to([.4,1.0,0])
        self.at(on('m2',0)-.06)
        self.play(FadeIn(bp,scale=1.6),run_time=.25); self.hit('stamp')
        self.at(on('m2',1)-.06)
        self.play(FadeIn(pz,scale=1.6),FadeOut(xm),run_time=.25); self.hit('stamp')
        nd=hl(head('no flat map keeps',92),head('every distance',104,CORAL),minor=True)
        self.at(on('m2',2)-.06)
        self.play(FadeIn(ne,scale=1.5),swap(wrong,nd),run_time=.36); self.hit('stamp')
        # 'The usual map keeps shapes, and pays with size. Toward the poles, it blows the land up.'
        grat=graticule(merc)
        frame_=SurroundingRectangle(grat,buff=.1,color=INK,stroke_width=5).set_fill(PAPER,1)
        ks=hl(head('the usual map',92),head('keeps shapes',104,TEAL))
        self.at(cue('m3')+.02)
        self.play(FadeOut(VGroup(gl,flat,bp,pz,ne)),FadeIn(VGroup(frame_,grat)),swap(nd,ks),run_time=.5); self.hit('swipe')
        circles=VGroup(*[tissot(la,lo,merc) for la in (0,30,55,72) for lo in (-60,-15,30)])
        ps=hl(head('and pays',96),head('with size',108,CORAL),minor=True)
        self.at(cue('m3','pays with size')-.12)
        self.play(swap(ks,ps),LaggedStart(*[FadeIn(c_,scale=.5) for c_ in circles[:6]],lag_ratio=.12),run_time=.6); self.hit('pop')
        bu=hl(head('near the poles:',92),head('blown up',108,CORAL),minor=True)
        self.at(cue('m3','poles')-.12)
        self.play(swap(ps,bu,'scale'),LaggedStart(*[FadeIn(c_,scale=.5) for c_ in circles[6:]],lag_ratio=.15),run_time=.6); self.hit('stamp')
        # 'Greenland looks as big as Africa. Africa is fourteen times bigger.'
        GLm=land(GREENLAND,merc,TEAL); AFm=VGroup(land(AFRICA,merc,GOLD),land(MADAGASCAR,merc,GOLD))
        gname=head('Greenland',56,INK).next_to(GLm,RIGHT,buff=.15); aname=head('Africa',56,INK).next_to(AFm,RIGHT,buff=.15)
        gb=hl(head('Greenland',100,TEAL),head('looks as big as',92),head('Africa',100,GOLD))
        self.at(on('m4',0)-.1)
        self.play(FadeOut(circles),FadeIn(GLm,scale=.9),FadeIn(gname),swap(bu,gb),run_time=.4); self.hit('pop')
        self.play(FadeIn(AFm,scale=.9),FadeIn(aname),run_time=.35); self.hit('pop')
        self.play(Indicate(GLm,color=TEAL,scale_factor=1.06),Indicate(AFm,color=GOLD,scale_factor=1.06),run_time=.9)
        GLs=land(GREENLAND,sinu,TEAL); AFs=VGroup(land(AFRICA,sinu,GOLD),land(MADAGASCAR,sinu,GOLD)); grs=graticule(sinu)
        x14=hl(head('Africa',100,GOLD),head('is',92),tex(r'14\times',120,CORAL),head('bigger',96))
        self.at(on('m4',3)-.06)
        self.riser(.6,self.t-.5)
        self.play(Transform(GLm,GLs),Transform(AFm,AFs),Transform(grat,grs),FadeOut(frame_),gname.animate.scale(.8).next_to(GLs,UP,buff=.1),
                  aname.animate.next_to(AFs,RIGHT,buff=.15),swap(gb,x14),run_time=.9,rate_func=smooth); self.hit('stamp'); self.hit('ding',self.t+.05); self.reveal('chime')
        # 'Want the sizes right? Then cut the map like an orange peel. Gaps again, and Greenland shrinks back down.'
        def lobe(c0,c1):
            pts=[sinu(la,c0+(c1-c0)*0) for la in np.linspace(-40,84,30)]
            return [sinu(la,c0) for la in np.linspace(-40,84,30)]
        lobes=VGroup()
        gaps=VGroup()
        for c0,c1 in ((-80,-40),(-40,0),(0,30),(30,60)):
            L=[sinu(la,c0) for la in np.linspace(-40,84,40)]+[sinu(la,c1) for la in np.linspace(84,-40,40)]
            lobes.add(Polygon(*L,stroke_color=INK,stroke_width=4,fill_color=PAPER,fill_opacity=1))
        for c_ in (-40,0,30):
            # where neighbouring lobes are cut apart above 35N: an orange-peel gap
            g_=Polygon(*[sinu(la,c_)+np.array([-.06*(la-35)/50,0,0]) for la in np.linspace(35,84,15)],*[sinu(la,c_)+np.array([.06*(la-35)/50,0,0]) for la in np.linspace(84,35,15)],
                       stroke_width=0,fill_color=CORAL,fill_opacity=.9)
            gaps.add(g_)
        sr=hl(head('want the',92),head('sizes right?',104,TEAL),minor=True)
        self.at(cue('m5')-.05)
        self.play(swap(x14,sr),run_time=.36); self.hit('swipe')
        op=hl(head('cut it like an',92),head('orange peel',104,GOLD))
        self.at(cue('m5','orange peel')-.15)
        self.add(lobes); self.bring_to_front(grat,GLm,AFm,gname,aname)
        self.play(FadeIn(lobes),swap(sr,op),run_time=.4); self.hit('pop')
        ga=hl(head('gaps',108,CORAL),head('again',96),minor=True)
        self.at(cue('m5','Gaps')-.12)
        self.play(FadeIn(gaps,scale=.6),swap(op,ga),run_time=.36); self.hit('stamp')
        gs=hl(head('Greenland',100,TEAL),head('back to true size',96),minor=True)
        self.at(cue('m5','Greenland')-.12)
        self.play(swap(ga,gs),Indicate(GLm,color=TEAL,scale_factor=1.15),run_time=.6); self.hit('ding')
        # 'So paper wraps a can, because a can is secretly flat. A ball never is.'
        camC=Cam(el=14,az=-80,scale=.85,cx=-2.6,cy=-.9); UVc=sheet_grid(2*np.pi*1.25,2.6,30,4)
        wk=ValueTracker(.45); bp_=ValueTracker(.2)
        can=always_redraw(lambda: draw_mesh(camC,roll(UVc,wk.get_value(),1.25)-np.array([0,1.25,0]),TEAL,back='#BFE3E0',grid=(3,1),grid_op=.5,outline_w=4))
        camB=Cam(el=24,az=-60,scale=1.0,cx=3.6,cy=-.9); UV2=sheet_grid(4.4,4.4,22,22); v=camB.basis()[0]
        ball=always_redraw(lambda: VGroup(ball_disc(camB,1.45),draw_mesh(camB,drape(UV2,1.45,bp_.get_value(),bp_.get_value())+np.array([0,0,.5*(1-bp_.get_value())]),PAPER,back='#E8E1D0',
                                                                       grid=(2,2),grid_op=.5,outline_w=3,cull=lambda p: np.dot(unit(p),v)<0 and bp_.get_value()>.5)))
        c0=tex('0',110,TEAL).move_to([-2.6,1.6,0]); bpl=tex('+',110,CORAL).move_to([3.6,1.6,0])
        fin=hl(head('a can is',96),head('secretly flat',108,TEAL))
        self.at(cue('e1')-.05)
        self.play(FadeOut(VGroup(lobes,gaps,grat,GLm,AFm,gname,aname)),swap(gs,fin),run_time=.35); self.hit('swipe')
        self.play(FadeIn(can),run_time=.25)
        self.play(wk.animate.set_value(1.),run_time=.95,rate_func=smooth); self.hit('whoosh',self.t-.9)
        self.play(FadeIn(c0,scale=1.4),run_time=.3); self.hit('pop')
        fin2=VGroup(VGroup(head('a can is',90),head('secretly flat.',100,TEAL)).arrange(RIGHT,buff=.25),VGroup(head('a ball',100,CORAL),head('never is.',90)).arrange(RIGHT,buff=.25)).arrange(DOWN,buff=.1)
        fit(fin2).move_to([HX,HY-.15,0])
        self.at(cue('e1','A ball never')-.15)
        self.play(FadeIn(ball,scale=.9),FadeOut(fin,run_time=.1),FadeIn(fin2,run_time=.3),run_time=.4); self.hit('swipe')
        self.play(bp_.animate.set_value(1.),run_time=.55,rate_func=smooth); self.hit('tear')
        self.play(FadeIn(bpl,scale=1.4),run_time=.25); self.hit('stamp'); self.hit('ding',self.t+.05); self.reveal('resolve')
        self.at(cue('e2')-.1)
        self.wave(); self.wave(.6,.1)
        self.finish()
