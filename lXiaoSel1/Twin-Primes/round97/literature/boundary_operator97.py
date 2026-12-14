"""R97-L14: exact rational checks of subset identities, not of the prime asymptotic."""
from fractions import Fraction as F
from math import log
from functools import lru_cache
from collections import Counter

def subset(m):
    i=m
    while True:
        yield i
        if not i: break
        i=(i-1)&m

def shape(a,p=None,n=None):
    N=sum(a); r=len(a); allm=(1<<r)-1
    def sign(m):return (-1)**m.bit_count()
    v=[0]*(1<<r); d=[1]*(1<<r)
    for m in range(1,allm+1):
        q=m&-m;i=q.bit_length()-1
        v[m]=v[m-q]+a[i]
        if p:
            d[m]=d[m-q]*p[i]
            assert (2*v[m]<N)==(d[m]**2<n)
    masks=[m for m in range(allm+1) if 2*v[m]<N]
    assert all(2*v[m]!=N for m in range(allm+1))
    def g(m):
        if m.bit_count()==1:return F(4*v[m]*(N-v[m]),N*N)
        if m.bit_count()==2:
            q=m&-m
            return F(8*v[q]*v[m-q],N*N)
        return F(0)
    @lru_cache(None)
    def W(S,e):
        t=N-2*v[S]
        return F(sum(sign(u)*max(t-8*v[u],0) for u in subset(e)),t)**2
    @lru_cache(None)
    def b(m):
        return g(m)-sum(b(s)*W(s,m-s) for s in subset(m) if 0<s<m)
    A=sum(sign(s) for s in masks)
    Q=sum(sign(s)*F(N-2*v[s],N)**2 for s in masks)
    P={s:b(s)*W(s,allm-s) for s in masks if s}
    assert sum(P.values())==Q-A
    out=Counter()
    # Inclusion/exclusion at several exact cutoffs; count T only once at alpha=1/8.
    for e,c in ((8,1),(6,1),(4,1),(25,12)):
        large=sum(1<<i for i,x in enumerate(a) if x*e>c*N)
        if p:
            assert all((p[i]**e>n**c)==bool((1<<i)&large) for i in range(r))
        AL=sum(sign(s) for s in masks if not s&large)
        PL=sum(val for s,val in P.items() if not s&large)
        A2=A;P2=sum(P.values())
        for T in subset(large):
            if T==0 or 2*v[T]>=N:continue
            assert T.bit_count() in (1,2,3)
            j=[m for m in subset(allm-T) if 2*(v[m]+v[T])<N]
            D=sum(sign(m) for m in j)
            FT=sum(sign(m)*F(N-2*(v[T]+v[m]),N)**2 for m in j)
            PT=sum(val for s,val in P.items() if s&T==T)
            assert PT==sign(T)*(FT-D)
            A2+=D;P2+=sign(T)*PT
            if T.bit_count()==1:
                assert A+D==-sign(allm-T)*D
            if e==8:
                out[T.bit_count()]+=1
                # (6) including j=0 and extra labels, all terms rational.
                for z in j:
                    src=sign(T)*sum(sign(m)*(F(N-2*(v[T]+v[m]),N)**2-1)
                                    for m in subset(z))
                    assert sum(b(T+s)*W(T+s,z-s) for s in subset(z))==src
                    out['source']+=1
                    if not z:
                        assert b(T)==sign(T)*(F(N-2*v[T],N)**2-1)
        assert A2==AL and P2==PL
        if e==8 and (allm-large).bit_count()<=4: assert AL==int(large==allm)
    return out

def main():
    # Strict, labelled shapes. The three large labels may be followed by small extras.
    fixtures=((14,15,16,1,2,3,50),(17,18,19,1,2,3,55),(7,8,9,1,2,24),(11,13,15,17,21,24))
    totals=Counter()
    for a in fixtures:totals+=shape(a)
    assert min(totals[i] for i in (1,2,3))>0
    print('formal',dict(totals))
    X=2**15;N=2*X+3;spf=list(range(N))
    for i in range(2,N):
        if spf[i]==i:
            for j in range(i*i,N,i):
                if spf[j]==j:spf[j]=i
    for h in (2,-2):
        counts=Counter();tested=0
        for n in range(X+1,2*X+1):
            if spf[n+h]!=n+h or spf[n]==n:continue
            val=n;p=[]
            while val>1:
                q=spf[val];p.append(q)
                val//=q
            if len(set(p))<len(p):continue
            a=[int((1<<44)*log(q)) for q in p]
            counts+=shape(a,p,n);tested+=1
        print('h',h,'squarefree composites',tested,'marks',dict(counts))
        assert tested>0 and counts[2]>0 and counts['source']>counts[1]

if __name__=='__main__':main()

