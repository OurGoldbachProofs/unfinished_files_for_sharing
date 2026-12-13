"""Exact corners and constructive checks; see two-pockets.md."""
from fractions import Fraction as F
from itertools import product
from random import Random
A=10**6
def n(t):return int(F(t)*A)
assert __debug__
def check(s,x,d,cap,c):
    # all arguments integer micro-units
    h=2*s-A
    t=s-x+10;U=A//2-x-d-50;V=t-U
    assert min(U,V)>0
    assert t+d<=s-537000+71000
    G0=2*h+4*d+140
    assert x-10-d-251501 >= G0
    vals=[]
    for er,eu,g in product((0,d),(0,d),(G0,G0+c,cap)):
        if g<G0:continue
        r=t+er;q=s-r;z=q-g;v2=2*(V+er-eu)
        H=q+2*r-(A-x);T=A-x+H+v2-z
        margins=[x-q,s-x,550000-s,640000-q-2*r,H,
                     v2-H-(x-q),x-H-v2-z,x-H-v2-F(T,2),
                     x-H-v2-F(3*T,2)+z,r-F(v2,2),v2,g,z]
        vals.extend(margins)
        assert min(margins)>0,(s,x,d,cap,c,er,eu,g,margins)
    return min(vals)
for alpha,cap,c in [(482000,214490,13000),(468500,187000,36000)]:
    for d,l,r in [(2000,527000,531600),(600,531600,535400),(150,535400,537000)]:
        worst=min(check(s,x,d,cap,c) for s,x in product((l,r),(alpha,489150)))
        print(alpha,cap,'tier',d,'all joint slacks >=',worst,'x 1e-6')
# Old low-s gates, including 2 exceptions below the new routing.
for top,x in [(527000,468500),(529300,471500)]:
    for lim,delta in [(518000,13000),(528000,2000),(534600,600)]:
        s=min(top,lim)
        assert 6*s-F(5,2)*x+F(7,2)*(35+delta)<2*A
        if lim>=top:break
    assert x>=537000-71000+35
assert 6*500100-F(5,2)*468500+F(7,2)*13035<1910000
# The small-mass invariants after allocating a coarser tier
for low,eq in [(527000,True),(529300,False)]:
    if eq:
        assert 500000-471500-2050>26000
        assert F(low-468500+10,3)<low-505000
    else:
        assert 13000+F(low-500000+2060,3)<low-505000
    assert low-500000+2060>26000
assert 531600-505000>26000 and 531600+11000-537000>4000
assert 535400+3000-537000>1200

def take(lumps,t):
    # descending, accept underneath t
    sel=[]
    while lumps and t>=lumps[-1]:
        y=lumps.pop()
        sel.append(y);t-=y
    return sel

def one(s,x,d,chunks,comp,c):
    t=s-x+10
    U=500000-x-d-50;V=t-U
    # chunks ascending include all small; comp >=0 is the
    # initial lump for q/d, mids are the intermediate sizes
    lumps=sorted(z for z in chunks if z<=13000)
    mids=[z for z in chunks if z>13000]
    u=v=0
    for du in (2000,600,150):
        p=[z for z in lumps if z>du]
        lumps=[z for z in lumps if z<=du]
        u+=sum(take(p,U-u));v+=sum(take(p,V-v))
        mids+=p
        assert t-u-v<=sum(lumps)
        if du==d:break
    while u<U:u+=lumps.pop()
    while u+v<t:v+=lumps.pop()
    assert U<=u<=U+d and t<=u+v<=t+d
    mids+=lumps
    G0=2*(2*s-A)+4*d+140
    g=comp
    while g<G0:g+=mids.pop()
    assert G0<=g<=max(comp,G0+c)
    r=u+v;q=s-r;z=q-g
    H=q+2*r-(A-x);T=A-x+H+2*v-z
    assert q<x and H>0 and 2*v>H+x-q
    assert H+2*v+max(z,F(T,2),F(3*T,2)-z)<x

rng=Random(168)
for cap,c,alpha in [(187000,36000,468500),(214490,13000,482000)]:
    for _ in range(5000):
        s=rng.randint(527000,537000)
        x=rng.randint(alpha,471499 if s<529300 and alpha<471500 else 489150)
        if s<529300 and x>=471500:continue
        d=2000 if s<531600 else 600 if s<535400 else 150
        large=rng.randint(0,cap)
        vals=[]
        for lim,size in [(150,3000),(600,11000),(2000,32000),(13000,71000)]:
            n0=s-537000+size
            while sum(vals)<n0:vals.append(rng.randint(1,lim))
        while sum(vals)<s-251501-large:vals.append(rng.randint(1,c))
        assert sum(vals)+large<=s
        one(s,x,d,vals,large,c)
print('OK')
