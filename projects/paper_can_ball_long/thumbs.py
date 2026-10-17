"""Thumbnail variants for Test & Compare (1280x720): manim -s -r 1280,720 thumbs.py ThumbA|ThumbB|ThumbC
All three ask the title's question: the same paper wraps the can, but wrinkles on the ball."""
from common import *  # noqa: F401,F403


def can_mesh(c,k):
    cam=Cam(el=14,az=-80,scale=k,cx=c[0],cy=c[1]); R=1.25; UV=sheet_grid(2*np.pi*R,3.0,30,12)
    col=lambda i,j: CORAL if 12<=i<15 and 3<=j<6 else TEAL  # the hook's coral square (one grid square)
    return draw_mesh(cam,roll(UV,1.,R)-np.array([0,R,0]),col,back='#BFE3E0',grid=(3,3),grid_op=.55,grid_w=3,outline_w=8)


def ball_mesh(c,k):
    cam=Cam(el=24,az=-60,scale=k,cx=c[0],cy=c[1]); UV=sheet_grid(4.4,4.4,26,26); v=cam.basis()[0]
    return VGroup(ball_disc(cam,1.45),draw_mesh(cam,drape(UV,1.45,1.,1.),lambda i,j: TEAL if ((i//3)+(j//3))%2 else '#3DB7B4',back='#BFE3E0',
                                                 grid=(3,3),grid_op=.5,grid_w=2.5,outline_w=6,cull=lambda p: np.dot(unit(p),v)<0))


def mark(ok,obj,s=1.0,w=26):
    """bold tick / cross drawn above an object"""
    if ok: m=VMobject(stroke_color=TEAL,stroke_width=w).set_points_as_corners([[-.45,0,0],[-.1,-.4,0],[.55,.45,0]])
    else: m=VGroup(Line([-.4,-.4,0],[.4,.4,0],color=CORAL,stroke_width=w),Line([-.4,.4,0],[.4,-.4,0],color=CORAL,stroke_width=w))
    m.set_cap_style(CapStyleType.ROUND)
    return m.scale(s).next_to(obj,UP,buff=.3)


class ThumbA(Scene):
    """can (tick) | ball (cross) | 'why?'"""
    def construct(self):
        self.camera.background_color=BG
        can,ball=can_mesh((-4.4,-1.35),1.45),ball_mesh((3.9,-1.45),1.7)
        self.add(can,ball,mark(True,can,1.3),mark(False,ball,1.3))
        self.add(head('why?',230,CORAL).move_to([-.25,2.85,0]))


class ThumbB(Scene):
    """same two objects, question in words"""
    def construct(self):
        self.camera.background_color=BG
        can,ball=can_mesh((-4.4,-2.0),1.2),ball_mesh((4.0,-2.1),1.4)
        self.add(can,ball,mark(True,can,1.0),mark(False,ball,1.0))
        t=VGroup(head('same paper.',130),head('why not the ball?',130,CORAL)).arrange(DOWN,buff=.15).move_to([0,2.95,0])
        self.add(fit(t,15.0))


class ThumbC(Scene):
    """no text: Delta with the can and the wrinkled ball"""
    def construct(self):
        self.camera.background_color=BG
        can,ball=can_mesh((-1.9,-1.35),1.4),ball_mesh((4.4,-1.45),1.7)
        self.add(can,ball,mark(True,can,1.3),mark(False,ball,1.3))
        d=DeltaCharacter().scale(2.0); d.move_to([-6.2,-1.5,0]); self.add(d)
        self.play(d.arm_to(np.array([-4.6,1.4,0])),run_time=.1)
