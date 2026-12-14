"""LD15 exact finite checks. Toy additive lengths; no limiting claim."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round89/long-divisors'))
from odd_check import sieve

def geometry():
    for d in (F(0),F(1,10**6)):
        t=F(6,5)*d; e=d/5; U=F(1,10)-3*d
        if d:
            assert 2*t+e<3*d and U<min(F(1,10)-7*t/5-e,F(1,2)-19*t-e)
        assert e<(1-42*t)/4 and t<F(1,42)
        assert 6*U>F(1,2)+2*d
        assert F(1,2)+2*d-4*U==F(1,10)+14*d
        assert F(1,2)-2*d-F(2,1000)>F(49,100)
        assert 2*F(1,1000)+F(501,1000)<F(51,100)
    # odd local factor in (3), including prime powers in d
    count=0
    for p in (3,5,7,11,13,17,19,23):
        K=F(p*(p-2),(p-1)**2)
        for j in range(4):
            D=p**j
            val=K*(F(1,D)+F(1,(p-2)*max(D,p)))
            expected=1 if j==0 else F(1,D-D//p)
            assert val==expected
            count+=1
    print('local identities:',count)

def divs(ps):
    out=[(1,0,1)]
    for p in ps:
        out += [(d*p,v+p.bit_length(),-s) for d,v,s in out]
    return out

def check(X=1<<16):
    A=sieve(2*X+2)
    stats={h:[0]*6 for h in (-2,2)}
    # (Y,U]=(17,59], Z_j=17,5,2. Artificial crossing at r=13.
    for n in range(X+1,2*X,2):
        hset=[h for h in stats if not A[n+h]]
        if not hset:continue
        a=n; ps=[]; N=0
        while a>1:
            p=A[a] or a
            ps.append(p)
            while a%p==0:N+=p.bit_length();a//=p
        bset=[p for p in ps if p>59]
        S=[p for p in ps if p<=17]
        j=next(j for j,Z in enumerate([17,5,2]) if prod(p for p in S if p<=Z)<=13)
        Z=(17,5,2)[j]
        r=[p for p in S if p<=Z]
        f=[]
        if j:
            for p in sorted(S):
                if p>Z:
                    f.append(p)
                    if prod(r+f)>13:break
            assert prod(r+f)>13 and max(f)<=(17,5)[j-1]
        d0=[p for p in S+bset if p not in r+f]
        w=5
        def K(x):return max(0,w-abs(2*x-N))
        missing={}; folded={}; full=good=0
        for d,x,s in divs(ps):
            v=s*K(x)
            assert K(x)==max(0,N+w-2*x)-2*max(0,N-2*x)+max(0,N-w-2*x)
            full+=v
            if any(d%p==0 for p in ps if 17<p<=59):
                good+=v; continue
            b=prod(p for p in bset if d%p==0)
            missing[b]=missing.get(b,0)+v
        for c,y,t in divs(f):
            for d,x,s in divs(d0):
                b=prod(p for p in bset if d%p==0)
                assert n%(prod(r+f)*d)==0
                v=s*t*sum(a*K(x+y+z) for _,z,a in divs(r))
                folded[b]=folded.get(b,0)+v
        assert missing==folded and full==good+sum(folded.values())
        for h in hset:
            cnt=stats[h]
            cnt[j]+=1
            cnt[3]+=any(folded.values())
            cnt[4]+=prod(ps)<n
            cnt[5]+=full
    assert all(all(x>0 for x in a[:5]) for a in stats.values())
    print('j=0,1,2; residual nonzero; repeats; signed toy total:',stats)

if __name__=='__main__':
    assert __debug__
    geometry()
    check()
