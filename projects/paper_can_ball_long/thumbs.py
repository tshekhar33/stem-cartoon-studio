"""Thumbnail variants for Test & Compare (1280x720): manim -s -r 1280,720 thumbs.py ThumbA|ThumbB|ThumbC
All three ask the title's question: the same paper wraps the can, but wrinkles on the ball."""
from common import *  # noqa: F401,F403


def can_mesh(c,k):
    cam=Cam(el=14,az=-80,scale=k,cx=c[0],cy=c[1]); R=1.25; UV=sheet_grid(2*np.pi*R,3.0,30,5)
    return draw_mesh(cam,roll(UV,1.,R)-np.array([0,R,0]),TEAL,back='#BFE3E0',grid=(3,1),grid_op=.55,grid_w=3,outline_w=8)


def ball_mesh(c,k):
    cam=Cam(el=24,az=-60,scale=k,cx=c[0],cy=c[1]); UV=sheet_grid(4.4,4.4,26,26); v=cam.basis()[0]
    return VGroup(ball_disc(cam,1.45),draw_mesh(cam,drape(UV,1.45,1.,1.),lambda i,j: TEAL if ((i//3)+(j//3))%2 else '#3DB7B4',back='#BFE3E0',
                                                 grid=(3,3),grid_op=.5,grid_w=2.5,outline_w=6,cull=lambda p: np.dot(unit(p),v)<0))


def mark(ok,pos,s=200):
    return tex(r'\checkmark' if ok else r'\times',s,TEAL if ok else CORAL).move_to(pos)


class ThumbA(Scene):
    """can (tick) | ball (cross) | 'why?'"""
    def construct(self):
        self.camera.background_color=BG
        self.add(can_mesh((-4.3,-1.0),1.55),ball_mesh((3.9,-1.2),1.75))
        self.add(mark(True,[-4.3,2.75,0]),mark(False,[3.9,2.75,0]))
        self.add(head('why?',230,CORAL).move_to([-.2,2.6,0]))


class ThumbB(Scene):
    """same two objects, bigger, question in words"""
    def construct(self):
        self.camera.background_color=BG
        self.add(can_mesh((-4.6,-1.3),1.45),ball_mesh((4.0,-1.4),1.65))
        self.add(mark(True,[-4.6,.95,0],170),mark(False,[4.0,1.25,0],170))
        t=VGroup(head('same paper.',130),head('why not the ball?',130,CORAL)).arrange(DOWN,buff=.15).move_to([0,2.85,0])
        self.add(fit(t,15.0))


class ThumbC(Scene):
    """no text: Delta with the can and the wrinkled ball"""
    def construct(self):
        self.camera.background_color=BG
        self.add(can_mesh((-2.0,-.9),1.5),ball_mesh((4.3,-1.0),1.8))
        self.add(mark(True,[-2.0,2.9,0]),mark(False,[4.3,3.0,0]))
        d=DeltaCharacter().scale(2.0); d.move_to([-6.3,-1.3,0]); self.add(d)
        self.play(d.arm_to(np.array([-6.3,1.6,0])),run_time=.1)
