"""Exact rational/integer Darboux certificate for stacked marks.
Usage: py -3 -B stacked.py ; standard Python only.
"""
import json
from fractions import Fraction as F
from functools import lru_cache

N=512
D=40*N
U=10**14

def lo(x):
    return (x.numerator*U)//x.denominator
def hi(x):
    return -lo(-x)
def dec(n):
    return f"{n//U}.{n%U:014d}"

@lru_cache(None)
def logarithm(x):
    assert 1<=x<=4
    h=(x-1)/(x+1)
    y=h*h
    n=28
    p=F(0)
    for i in reversed(range(n)):
        p=p*y+F(1,2*i+1)
    v=2*h*p
    return F(lo(v),U), F(hi(v+2*h**(2*n+1)/(1-y)/(2*n+1)),U)

def cell(j):
    p=7*N+j
    l=F(p,D); u=F(p+1,D)
    ll=logarithm((1-2*u)/u)[0]
    hh=logarithm((1-2*l)/l)[1]
    f=4/(1+ll)
    out={'f':f,'u':u}
    if j<N:
        gmin=(1+ll)/(1-l);gmax=(1+hh)/(1-u)
        qlo=2*logarithm((F(3,5)-2*u)/u)[0]/(F(3,5)-l)/gmax
        qhi=2*logarithm((F(3,5)-2*l)/l)[1]/(F(3,5)-u)/gmin
        assert 0<=qlo<qhi<f
        out.update(qlo=qlo,qhi=qhi,mass=gmax*logarithm(u/l)[1])
    return out

def levy(W,V):
    low=high=0
    # Each rectangle has width 1/D in both coordinates.
    for i in range(N):
        r=7*N+i
        for j in range(i+1,N):
            q=7*N+j
            # 2/(r*q*(3/5-q-r)), upper endpoints for first two factors,
            # lower endpoints for the last factor.
            low+=2*min(W[i],V[j])*D//((r+1)*(q+1)*(24*N-q-r))
        for j in range(N,3*N):
            q=7*N+j
            if 4*(r+1)+(q+1)>D:break
            high+=4*min(W[i],V[j])*D//((r+1)*(q+1)*(D-q-2*r))
    return low,high

def verify(K,P,cells):
    assert 5*P<=K
    free=[lo(K-d['f']-d['qhi']) for d in cells[:N]]
    assert min(free)>0
    W=[lo(P)]*N
    for i in reversed(range(N)):
        W[i]=min(free[i],W[i+1] if i+1<N else lo(P))
    V=[min(W[i],free[i]-W[i]) for i in range(N)]
    V.extend(min(lo(P),lo((K-d['f'])/2)) for d in cells[N:])
    assert all(0<=x<=lo(P) for x in V)
    assert all(x<=y for x,y in zip(W,W[1:]))
    assert all(x>=y for x,y in zip(V[N:],V[N+1:]))
    cost=0
    for i,d in enumerate(cells[:N]):
        u,v=F(W[i],U),F(V[i],U)
        assert 0<=v<=u<=P and u+v+d['f']+d['qhi']<=K
        cost+=hi(d['mass']*d['qhi']*(u+max(0,u-d['qlo'])))
    for d,v in zip(cells[N:],V[N:]):
        assert 2*F(v,U)+d['f']<=K
    low,high=levy(W,V)
    C5=F(10,3)*F(5,7)**4/576
    tail=hi(2*P*C5)
    gain=low+high-cost-tail
    previous=F(804951,100000) if K==F(12,5) else F(1163494,100000)
    return dict(K=str(K),P=str(P),N=N,low_mark_lower=dec(low),
                high_mark_lower=dec(high),low_debit_upper=dec(cost),
                fifth_upper=dec(tail),net_saving_lower=dec(gain),
                new_normalized_upper=dec(hi(previous)-gain))

if __name__=='__main__':
    cells=[cell(j) for j in range(3*N)]
    results=[verify(F(12,5),F(17,100),cells),verify(F(10,3),F(57,100),cells)]
    print(json.dumps(results,indent=2))
