"""Vertex checks for the exponent ledger only; no imported project code."""
from fractions import Fraction as F
from itertools import combinations
def vertices(cuts):
    pts=set()
    for (a,b,c),(u,v,w) in combinations(cuts,2):
        det=a*v-b*u
        if not det: continue
        p,s=(c*v-b*w)/det,(a*w-c*u)/det
        if all(i*p+j*s<=r for i,j,r in cuts): pts.add((p,s))
    return sorted(pts)

def box(delta):
    return [(F(0),-1,-F(1,2)),(-F(1),1,0),(F(10),5,8-delta),(F(243),146,207-delta)]

def ledger(p,s,eta):
    t=p+s-1
    u=2*p-1+eta
    first=t+3*p-3*s-8*u
    assert first<=0
    high=t+F(3,2)*s+2*u+F(7,64)*max(0,3*p-2*s-7*u)
    assert high==max((10*p+5*s-8)/2+2*eta,(243*p+146*s-207)/64+F(79,64)*eta)+1
    return 2*t,2*p-u,F(3,2)*p+t-u/2,p+s+t/2-3*u/2,high

verts=vertices(box(F(0)))
assert verts==[(F(1,2),F(1,2)),(F(207,389),)*2,(F(19,35),F(18,35)),(F(11,20),F(1,2))]
print('closed exponents only', *verts)
delta=F(1,1000)
eta=delta/512
checked=vertices(box(delta/2))
loss=[1-max(v) for v in zip(*(ledger(p,s,eta) for p,s in checked))]
print('margins squared', *loss)
assert min(loss)>=eta
p,s=F(548,1000),F(501,1000)
assert 10*p+5*s<8-delta and 243*p+146*s<207-delta and 325*p+64*s>207
print('added block',p,s,'old,new,new',float(325*p+64*s),float(10*p+5*s),float(243*p+146*s))
assert F(389*11,21)<207-delta
print('double marker overlap covered:', F(389*11,21), '<',207-delta)

