from manim import *
import numpy as np

class FunctionRoad(VGroup):
    """Curve world for a scalar function, with exact secant and tangent geometry."""
    def __init__(self, func, x_range=(-3,3), x_unit=1, y_unit=1, origin=ORIGIN, **kwargs):
        super().__init__(**kwargs)
        self.func=func; self.x_unit=x_unit; self.y_unit=y_unit; self.origin=np.array(origin)
        self.road=ParametricFunction(lambda t:self.point(t),t_range=[*x_range,.025],color='#16243A',stroke_width=20)
        self.centerline=self.road.copy().set_stroke('#F4C542',width=2,opacity=.8)
        self.add(self.road,self.centerline)
    def point(self,x):
        return self.origin+RIGHT*x*self.x_unit+UP*self.func(x)*self.y_unit
    def secant_slope(self,x,h):
        return (self.func(x+h)-self.func(x))/h
    def line_at(self,x,slope,length=4,color='#EF6A67'):
        p=self.point(x); v=RIGHT*self.x_unit+UP*slope*self.y_unit; v=v/np.linalg.norm(v)
        return Line(p-v*length/2,p+v*length/2,color=color,stroke_width=7)
