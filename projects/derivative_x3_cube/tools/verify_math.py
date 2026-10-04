#!/usr/bin/env python3
"""Verify every number spoken or displayed in the x^3 cube film (exact rational arithmetic)."""
from fractions import Fraction as F
import math, sys
ok=True
def chk(name, cond, detail=""):
    global ok; ok&=bool(cond); print(("PASS " if cond else "FAIL ")+name+(("  | "+detail) if detail else ""))

s=F(2); d=F(1,100)
V0=s**3; V1=(s+d)**3; gain=V1-V0
slab=s*s*d; rod=s*d*d; speck=d**3
chk("V(2)=8", V0==8)
chk("V(2.01)=8.120601", V1==F("8.120601"), str(float(V1)))
chk("gain=0.120601", gain==F("0.120601"))
chk("one slab 2x2x0.01 = 0.04", slab==F("0.04"))
chk("three slabs = 0.12", 3*slab==F("0.12"))
chk("one rod 2x0.01x0.01 = 0.0002", rod==F("0.0002"))
chk("three rods = 0.0006", 3*rod==F("0.0006"))
chk("speck 0.01^3 = one millionth", speck==F(1,10**6))
chk("slabs+rods+speck == gain exactly", 3*slab+3*rod+speck==gain)
chk("slabs are 99.5% of the gain", abs(float(3*slab/gain)-0.99499)<1e-4, f"{float(3*slab/gain):.5f}")
chk("rods 0.5% ; speck 1 part in 120,601", abs(float(3*rod/gain)-0.004975)<1e-5 and gain/speck==120601, f"rods {float(3*rod/gain):.5f}")
# shrink the nudge: gain/nudge
rows={}
for k in (F(1,100),F(1,1000),F(1,10000)):
    rows[k]=((s+k)**3-s**3)/k
chk("gain/nudge: 12.0601, 12.006001, 12.00060001", rows[F(1,100)]==F("12.0601") and rows[F(1,1000)]==F("12.006001") and rows[F(1,10000)]==F("12.00060001"), str([float(v) for v in rows.values()]))
chk("limit: 3*2^2 = 12", 3*s**2==12)
chk("gain/nudge = 3x^2 + 3x*dx + dx^2 identity", all(r==3*s**2+3*s*k+k*k for k,r in rows.items()))
# centered growth: six slabs each move d/2
h=d/2
six=6*(s*s*h); twelve=12*(s*h*h); eight=8*h**3
chk("centered growth: 6 slabs x 2x2x0.005 = 0.12", six==F("0.12"))
chk("centered growth: 12 rods = 0.0006 ; 8 corners = 1e-6 ; total = gain", twelve==F("0.0006") and eight==F(1,10**6) and six+twelve+eight==gain)
# graph part
V=lambda x:x**3
chk("tangent slope at x=2 is 12; at x=3 is 27; slab area x3: 3*4=12, 3*9=27", 3*2**2==12 and 3*3**2==27 and V(3)==27)
# numeric derivative sanity
nd=lambda x,h=1e-6:(V(x+h)-V(x-h))/(2*h)
chk("numeric derivative at 2 -> 12, at 3 -> 27", abs(nd(2)-12)<1e-6 and abs(nd(3)-27)<1e-5)
# power rule by counting: coefficient of dx in (x+dx)^n is n*x^(n-1)

from math import comb
for n in (3,4,5,10):
    chk(f"(x+dx)^{n}: dx coefficient is {n}*x^{n-1}", comb(n,1)==n)
chk("x^4 -> 4x^3 at x=2: 32 ; numeric", abs(((2+1e-6)**4-(2-1e-6)**4)/2e-6-32)<1e-4)
print("\nALL PASS" if ok else "\nSOME FAIL"); sys.exit(0 if ok else 1)
