import math
from fractions import Fraction as F
def sec(s,a,b): return (s(b)-s(a))/(b-a)
out=[]
def chk(name,cond,detail=""):
    out.append((name,cond,detail)); print(("PASS " if cond else "FAIL ")+name+(" | "+detail if detail else ""))

# E1 tank: r=2t -> 9 L (triangle) ; r=3t^2 -> 27 L = 3^3
chk("tank r=2t, 0..3: triangle 1/2*3*6 = 9 = t^2 at 3", F(1,2)*3*6==9==3**2)
n=200000; riem=sum(3*((i+0.5)*3/n)**2*(3/n) for i in range(n))
chk("tank r=3t^2, midpoint sum 0..3 -> 27 = 3^3", abs(riem-27)<1e-6, f"{riem:.8f}")
# E2 paradox: s=t^2 from t=1
s=lambda t:t*t
vals=[sec(s,1,1+h) for h in (1,0.5,0.1,0.01,0.001)]
chk("paradox s=t^2 secants 1->1+h: 3,2.5,2.1,2.01,2.001 -> 2", all(abs(a-b)<1e-9 for a,b in zip(vals,[3,2.5,2.1,2.01,2.001])), str([round(v,6) for v in vals]))
# E3 cube 2 -> 2.01
d=2.01**3-8
chk("cube 2->2.01 gain 0.120601 = 3 slabs .12 + 3 edges .0006 + corner 1e-6", abs(d-(0.12+0.0006+1e-6))<1e-12, f"{d:.9f}")
# E4 rectangle 3x2, +0.01 each
A=3.01*2.01-6
chk("rectangle 3x2 -> 3.01x2.01 gain .0501 = .03+.02+.0001", abs(A-(0.03+0.02+0.0001))<1e-12, f"{A:.6f}")
# E5 chain rule misconception: z=sin(x^2) at x=2
z=lambda x:math.sin(x*x); h=1e-6
num=(z(2+h)-z(2-h))/(2*h); right=math.cos(4)*4; wrong=math.cos(2)*4
chk("chain rule sin(x^2) at x=2: correct cos(4)*4 matches numeric; cos(2)*4 does not", abs(num-right)<1e-6 and abs(num-wrong)>0.5, f"numeric={num:.5f} correct={right:.5f} wrong(outer at x)={wrong:.5f}")
# E6 exponentials slope at 0
sl=lambda b,h=1e-3:(b**h-1)/h
chk("slope at 0: 2^t ~0.693, 3^t ~1.099, e^t ~1.0005 (h=0.001)", abs(sl(2)-0.6934)<1e-3 and abs(sl(3)-1.0992)<1e-3 and abs(sl(math.e)-1.0005)<1e-3, f"{sl(2):.4f} {sl(3):.4f} {sl(math.e):.4f}")
# E7 ladder 3-4-5
L=5; y=lambda x:math.sqrt(L*L-x*x)
dy=y(3.01)-y(3.0); pred=-(3/4)*0.01
chk("ladder foot 3->3.01 top drops .00752 ~ pred .0075", abs(dy-pred)<1e-4, f"dy={dy:.6f} pred={pred:.6f}")
v=lambda yy:(math.sqrt(L*L-yy*yy)/yy)*0.5
chk("ladder top speed model: y=4 -> .375, y=.1 -> ~25, y=.01 -> ~250 m/s", abs(v(4)-0.375)<1e-9 and abs(v(0.1)-24.995)<0.01 and abs(v(0.01)-249.99)<0.1, f"{v(4):.3f} {v(0.1):.3f} {v(0.01):.3f}")
# E8 limits
chk("sin(x)/x: .1 -> .998334, .01 -> .999983", abs(math.sin(.1)/.1-0.998334)<1e-6 and abs(math.sin(.01)/.01-0.999983)<1e-6, f"{math.sin(.1)/.1:.6f} {math.sin(.01)/.01:.6f}")
# E10 half a t^2
chk("a=2,t=3: v=6, triangle area 1/2*3*6=9 = 1/2*a*t^2", F(1,2)*3*6==F(1,2)*2*9==9)
# E11 taylor sin(.5)
x=0.5; p1=x; p2=x-x**3/6; p3=p2+x**5/120
chk("sin(.5) Taylor: .5, .4791667, .4794271 vs true .4794255", abs(p2-0.4791667)<1e-7 and abs(p3-0.4794271)<1e-7 and abs(math.sin(x)-0.4794255)<1e-7, f"{p1} {p2:.7f} {p3:.7f} true={math.sin(x):.7f}")
# E13 i^i
ii=[math.exp(-(math.pi/2+2*math.pi*k)) for k in (0,1,-1)]
chk("i^i principal e^(-pi/2)=0.2079; k=1: 3.88e-4; k=-1: 111.3", abs(ii[0]-0.2078796)<1e-7 and abs(ii[1]-3.88203e-4)<1e-8 and abs(ii[2]-111.3178)<1e-3, str([round(i,7) for i in ii]))
c=complex(1,1)*0+ (2*(1+1j))
chk("complex stretch: z^2 at 1+i -> 2z=2+2i: |2z|=2.828, rotation 45deg", abs(abs(c)-2*math.sqrt(2))<1e-12 and abs(math.degrees(math.atan2(c.imag,c.real))-45)<1e-9)
chk("x^2 local stretch: [3,3.01] -> [9,9.0601] length .0601 ~ 6*.01", abs(3.01**2-9-0.0601)<1e-12)

# --- additions: product-rule strips, compounding ladder to e, ladder 3/8, half-a-t-squared "missing half"
chk("product rule 3x2 +0.01: strips .02 (u grows) + .03 (v grows) + corner .0001", abs(0.01*2-0.02)<1e-12 and abs(0.01*3-0.03)<1e-12 and abs(3.01*2.01-6-(0.02+0.03+0.0001))<1e-12)
comp=[(1+1/n)**n for n in (1,2,12,365)]
chk("compounding 100%/yr: 2, 2.25, 2.6130 (monthly), 2.7146 (daily) -> e=2.71828", abs(comp[0]-2)<1e-12 and abs(comp[1]-2.25)<1e-12 and abs(comp[2]-2.61304)<1e-5 and abs(comp[3]-2.71457)<1e-5 and comp[3]<math.e, str([round(c,5) for c in comp]))
chk("ladder opening line: foot 3 m out, foot speed 0.5 m/s -> top falls 3/8 = 0.375 m/s", F(3,4)*F(1,2)==F(3,8)==F(375,1000))
chk("accel 2 m/s^2 for 3 s: v=6, 'speed x time' = 18, true distance 9 = the missing half", 6*3==18 and 18-9==9)
chk("0/0 forms: x/x->1, 2x/x->2, 100x/x->100, x^2/x->0 (checked at x=1e-6)", abs((1e-6)/(1e-6)-1)<1e-9 and abs(2e-6/1e-6-2)<1e-9 and abs(100e-6/1e-6-100)<1e-9 and (1e-6)**2/1e-6<1e-5)


# --- additions 2: product rule vs naive rule on x^2 * x^3; sin partial sums at x=3; sin(.5) error
x=1.0; naive=(2*x)*(3*x*x); true=5*x**4; prod=(2*x)*(x**3)+(x**2)*(3*x*x)
chk("product rule on x^2*x^3 at x=1: u'v'+... = 5 matches power rule; naive u'v' = 6 does not", prod==true==5.0 and naive==6.0)
ps=[3-3**3/6, 3-3**3/6+3**5/120, 3-3**3/6+3**5/120-3**7/5040]
chk("sin(3) partial sums: -1.5, 0.525, 0.0911 -> sin 3 = 0.1411 (two terms fail badly at x=3)", abs(ps[0]+1.5)<1e-12 and abs(ps[1]-0.525)<1e-12 and abs(ps[2]-0.0911)<1e-3 and abs(math.sin(3)-0.14112)<1e-5, str([round(p,4) for p in ps]))
chk("sin(.5): two-term error is 0.000259", abs((math.sin(.5)-(.5-.5**3/6))-0.000259)<1e-6)

print()
for L_ in (4,5,6,8,10): print(f"40% of {L_} min = {0.4*L_:.2f} min = {int(0.4*L_)}:{int(round((0.4*L_-int(0.4*L_))*60)):02d}")
print("ALL PASS" if all(c for _,c,_ in out) else "SOME FAIL")
