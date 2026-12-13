"""Exact endpoint checks for the selected-divisor upgrade, not a sieve score.
py -3 -B cell14666.py
"""
from fractions import Fraction as F
from itertools import product
assert __debug__
def t(s): return F(str(s))
def show(x): return f"{float(x):.12f}"
rho,N=t(.296),8192
h=rho/N
Q=t(.529924); d=t(.000011); d0=t(.0000104)
a=t(.419736); c=t(.4197365); omg=t(.01496205)
L=t(.529923998); H=t(.529924002)
eps=F(1,10**8); gamma=a-F(1,10**10)
s=t(.26130); B=t(.129605); K=t(.894); R=t(.590)
assert (3*c-1)/2<B and 14666*h<Q<14667*h
assert 61140*14666*h>32399
assert K+R<t(1.5) and 4*K-R<3 and 6*K<t(5.5)
assert min(R*t(.12),s-2*t(.0809))>t(.0696)
assert s>t(.0985)+2*t(.0809)
assert L-s-K*B>max(t(.0985),t(.1909)-t(.057))
assert L-s-K*B>t(.1303)
assert s>t(.2073)
print("cell",show(14666*h),"old ceiling at d=0",show(F(32399,61140)))
print("geometry R >=",show(L-s-K*B),"A >=",show(R*t(.12)))
# all choices in the density tests, not just the most expensive one
for t0,t1,k,loss in [(F(0),t(.12),F(6,7),d),(t(.12),B,K,2*d)]:
    acc=[[] for _ in range(16)]
    for q,v,m in product([L,H],[s-d,s],[t0,t1]):
        u=q-v; l=u-v; k0=1+u-2*q-m
        assert u>k*m
        cost=[2*m-k0-2*l, 2*m-v-2*l, m-k0-l, 2*m-k0-l+(k0-u)/2]
        for j in [m,2*m-u/3+(loss-k*m)/3]:
            cost.extend([j+(v-2*k0)/3,j+(k0+u-v)/3])
        for i,(z,b) in enumerate(product([F(0),2*m-v],cost)):
            acc[i].append(q-F(1,2)-v/4+(2*m+z+b)/12)
    print("t",show(t0),show(t1),"max",show(max(max(r) for r in acc)))
    print("powers",*[show(max(r)) for r in acc])
    assert max(max(r) for r in acc)<-t(.000017)
central=[(B+3*H+s)/2-1,B+3*H/2-1]
print("central",*[show(x) for x in central])
assert max(central)<-t(.009)
assert H<t(.5)+2*omg and t(.465)<t(.5)-2*omg
assert max(12*omg+6*d,16*omg+7*d,t(.3)+8*omg+t(3.2)*d)<gamma
assert t(.93)+4*omg+2*d<1
assert gamma-3*eps-t(.3646)>t(.055) and L-t(.465)>t(.064)
assert 1-t(.465)-6*eps-H>t(.005)
assert gamma+2-4*H-2*d-58*eps>t(.300017)
assert 4*L-2>t(.0985)
assert d0+eps/10<d
q1=H-t(.465)+t(.00001)+d
rq2=2*H-t(.465)+t(.00001)+d
hs=2*H-1+t(.00001)+d
paired=[2*hs+(rq2+t(.062)+d)/6-t(.465)/2,2*hs-t(.465)+t(.00001)+d,hs-2*(t(.031)-d)]
print("paired",*[show(x) for x in paired])
assert max(paired)<-t(.002)
assert q1<t(.065) and rq2<t(.595) and hs<t(.060)
I=t(.355); b=t(.16050)
assert t(.25)+7*omg+2*d<I and a+t(.5)+2*omg<1
assert b>t(.16) and b<1-2*a and 3*b>a and 7*b>1 and 1-a-t(.355001)>a/2
assert 2*(a-(1-2*a))<1-a and 5*(1-2*a)+t(.1705)<1 # diagnostic only
assert t(.529925)+max(t(.36),t(.32),b,a)<1 and t(.529925)<t(.531)
print("PASS arithmetic only; no assertion of distribution or 36-shift score.")