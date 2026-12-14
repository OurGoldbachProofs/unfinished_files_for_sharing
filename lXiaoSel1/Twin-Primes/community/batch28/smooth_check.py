"""Finite checks for smooth-tail. Standard library; no project imports."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import log, prod, isqrt, comb

D=6000
spf=list(range(D+1))
for i in range(2,isqrt(D)+1):
    if spf[i]==i:
        for t in range(i*i,D+1,i):
            if spf[t]==t:spf[t]=i
def factors(n):
    t=[]
    while n>1:
        t.append(spf[n]); n//=spf[n]
    return t[::-1]
def charge(v):
    p=ans=1
    for x in v:ans=max(ans,p*x**3);p*=x
    return ans

def parse(v,y):
    singles=[]; small=[]; short=[]
    for p in v:
        if p>y: singles.append([p]);continue
        short.append(p)
        if prod(short)>=y:
            small.append(short);short=[]
    if short:small.append(short)
    return singles,small

def blocks():
    ntest=0; split=0
    for n in range(2,D+1):
        v=factors(n)
        if len(set(v))!=len(v):continue
        for y in (3,5,7,10,17):
            a,b=parse(v,y)
            assert all(p[0]>y for p in a)
            for i,t in enumerate(b):
                assert max(t)<=y and prod(t)<y*y and prod(t)//min(t)<y
                if i<len(b)-1:assert prod(t)>=y
            assert all(min(s)>max(t) for s,t in zip(a+b,(a+b)[1:]))
            assert n==prod(map(prod,a+b))
            t=1; rank=1
            for x in a+b:
                rank=max(rank,t*charge(x));t*=prod(x)
            assert rank==charge(v)
            # Presence of a marker divisor at [y,y^2].
            actual=any(n%u==0 for u in range(y,min(n,y*y)+1))
            assert actual==(any(y<p<=y*y for p in v) or prod(p for p in v if p<=y)>=y)
            ntest+=1
            if len(b)>1:split+=1
    print('unique-block tests',ntest,'multi',split)

def pack():
    # All real capacity triples are not needed for these integral exponent tests:
    # if a capacity can be rounded down, the remaining integral loads see no change.
    n=0;fails=0
    for size in range(1,6):
        for v in product(range(1,5),repeat=size):
            if v!=tuple(sorted(v,reverse=True)):continue
            gate=max(sum(v[:i])+3*t for i,t in enumerate(v))
            for q in (gate-1,gate,gate+1):
                # third-integer mesh contains both a bad triple below the test
                # and a family of good triples at and above it.
                ok=True
                for a in range(3*q+1):
                    for b in range(3*q+1-a):
                        caps=[a,b,3*q-a-b]
                        for t in v:
                            j=caps.index(max(caps))
                            if caps[j]<3*t:
                                assert q<gate
                                full=any(all(3*sum(s for c,s in zip(choice,v) if c==l)<=x
                                        for l,x in enumerate((a,b,3*q-a-b)))
                                    for choice in product(range(3),repeat=size))
                                if not full:
                                    ok=False;fails+=1;break
                                break
                            caps[j]-=3*t
                        n+=1
                        if not ok:break
                    if not ok:break
                assert ok==(q>=gate)
    print('capacity tests',n,'counterexamples below',fails)

def inverse():
    fs=[factors(n) for n in range(D+1)]
    coef=[F(0)]*(D+1)
    for n in range(1,D+1,2):
        v=fs[n]
        if len(set(v))==len(v):coef[n]=F((-1)**len(v),prod(p-1 for p in v))
    ntest=0
    for y in (2,5,7,11,17,37):
        conv=[F(0)]*(D+1)
        for r in range(1,D+1,2):
            if r>1 and fs[r][-1]<=y:continue
            w=F(1,prod(p-1 for p in fs[r]))
            for j in range(1,D//r+1,2):
                conv[r*j]+=w*coef[j]
        for n in range(1,D+1):
            assert conv[n]==(coef[n] if n==1 or fs[n][0]<=y else 0)
            ntest+=1
    print('inverse coefficients incl. repeated factors',ntest)

def volume(lo=True,R=3000):
    # Independent adaptation of LD3. Region uses .603 not .610.
    # Rounded outward in harmonic price. For lower bounds on (6) the
    # integrand is >= 39.39, for upper bounds <= 47.30. These are NOT savings.
    assert R%1000==0
    H,C,T,G=(R*x//1000 for x in (622,524,603,5))
    unit=10**30; K=16
    rows=[[0]*(T+1) for _ in range(K+1)]; rows[0][0]=unit
    sums=[0,0]
    for i in range(H//3-int(lo),G-1,-1):
        for k in (range(K-1,-1,-1) if lo else range(K)):
            end=min(H-3*i-(k+3)*lo,T-i-(k+1)*lo)
            for s in range(k*i,end+1):
                w=rows[k][s]
                if w==0:continue
                w=w//(i+1) if lo else (w+i-1)//i
                rows[k+1][s+i]+=w
                if (s+i>=C if lo else s+i+k+1>C):
                    # s+i = sum of lower endpoints, k+1 = total spread in mesh indices
                    # log(2) between .6931 and .6932
                    bracket=10000*100*(R-s-i-(k+1)*lo)-(3069 if lo else 3068)*R
                    sums[(k+1)%2]+=bracket*w
    return tuple(F(v,10000*R*unit) for v in sums)

if __name__=='__main__':
    blocks();pack();inverse()
    assert .6931<sum(F(2,3**(2*i+1)*(2*i+1)) for i in range(7))<.6932-F(3,3**15)
    assert 39.39<log(2)+100*(1-.603)-1<log(2)+100*(1-.524)-1<47.30
    lo=volume();hi=volume(False)
    assert all(0<a<b for a,b in zip(lo,hi))
    print('additional even/odd numerators common 10^34*3000',
          [(x*(10**34*3000)).numerator for x in lo],
          [(x*(10**34*3000)).numerator for x in hi])
    print('additional even/odd lower',tuple(map(float,lo)),'upper',tuple(map(float,hi)))
