"""LD8, integer identities on squarefree true rows. No limiting claim is tested."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import prod

X=2**18
N=2*X+2
spf=list(range(N+1))
for p in range(2,N+1):
    if spf[p]==p:
        for n in range(p*p,N+1,p):
            if spf[n]==n: spf[n]=p


def factors(n):
    f=[]
    while n>1:
        f.append(spf[n])
        n//=f[-1]
    return f


def plus(S,T,m=1):
    for k,v in T.items():
        S[k]+=m*v


def block(keys,rest,A):
    # Coefficients of C_i log p, C_0=1, C_i a formal marker per small prime.
    mu=(-1)**len(keys)
    big=sum(k>A for k in keys)
    items=Counter()
    for p in rest:
        items[0,p]=-mu*(1-big)
        for k in keys:
            if k<=A:items[k,p]=-mu
    return items


def cut(x,a,b):
    k=round(x**(a/b))
    while (k+1)**b <= x**a: k+=1
    while k**b>x**a: k-=1
    return k


def sample(h):
    Y=2
    A,D=cut(X,36,100),cut(X,495,1000)
    assert Y<A<D and A**3>2*X
    count=Counter()
    for n in range(X+1,2*X+1):
        if spf[n]<=Y or spf[n+h]!=n+h: continue
        f=factors(n)
        if len(set(f))<len(f):continue
        g=sum(p>A for p in f)
        assert g<=2
        count[g]+=1
        full,may,rough,smooth,gamma,leak=[Counter() for _ in range(6)]
        for j in range(len(f)+1):
            for z in combinations(f,j):
                rest=[p for p in f if p not in z]
                a=block(z,rest,A)
                plus(full,a)
                if prod(z)<=D:
                    plus(may,a)
                    if any(k>A for k in z):plus(leak,a)
                else:
                    plus(rough,a)
                    if all(k<=A for k in z):
                        plus(smooth,a)
                        if a:
                            assert len(z)>=2 and len(f)>=3 and max(f)<=2*X/A
                            count['smooth term']+=1
                    elif len(z)==1:assert not any(a.values())
        theory=Counter()
        if len(f)==1: theory[0,f[0]]=-1
        if len(f)==2:
            for p,q in (f,f[::-1]):
                if p<=A:theory[p,q]+=1
                else:theory[0,q]-=1
        plus(full,theory,-1)
        assert not any(full.values())
        plus(may,rough)
        plus(may,theory,-1)
        assert not any(may.values())
        if g==1:
            u=f[:-1]
            if len(u)==2:
                gamma[u[0],u[1]]=gamma[u[1],u[0]]=1
                count['triple']+=1
            if any(leak.values()):count['leak']+=1
            # long = smooth - gamma - leak exactly
            plus(rough,smooth,-1)
            plus(rough,gamma)
            plus(rough,leak)
            assert not any(rough.values())
    assert min(count[j] for j in (0,1,2,'smooth term','triple','leak'))>0
    print('h/Y/A/D',h,Y,A,D,dict(count))


def prices():
    low=2*sum(F(1,3)**(2*i+1)/(2*i+1) for i in range(20))
    high=low+2*F(1,3)**41/41/(1-F(1,9))
    gate=2-high
    assert gate>F('1.3068528')
    cap=F('3.243310')
    up=2-low+cap*high**2/2
    assert up<F('2.085982')
    print('2-log 2 >',float(gate)-1e-14,'optional cap',float(up)+1e-14)


if __name__=='__main__':
    assert __debug__
    prices()
    sample(2)
    sample(-2)
