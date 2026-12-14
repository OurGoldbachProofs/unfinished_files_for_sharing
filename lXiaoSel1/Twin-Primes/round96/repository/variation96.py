"""R96r-E. Exact rational 15th moment constant; order and true-row checks."""
from fractions import Fraction as F
from itertools import permutations,combinations,groupby
from math import gcd,isqrt,prod,comb
from pathlib import Path
from hashlib import sha256
from random import Random
from bisect import bisect_left as bl, bisect_right as br
assert __debug__
assert sha256(Path(__file__).with_name('clusters96.py').read_bytes()).hexdigest().startswith('8cc79ab2')
from clusters96 import primes,pack
def pairfactor(p):
    return (F(p*(p-3),(p-1)*(p-2)), F(p,p-1))
def c15():
    n=1000
    ps=primes(n)
    s=15
    c=F(8*2**s)
    for p in range(3,n+1):
        if not ps[p]:continue
        B,G=pairfactor(p)
        c*=((p-2)*B**s+G**s)/(p-1)
    c/=1-F(16,999)
    assert c<751000000
    assert F(439,100)**s>F(14,13)**14*2*751000000
    a=F(61,200)
    x=1-2*a # log((1-a)/a) = 2 atanh(x)
    loghi=2*sum(x**k/k for k in range(1,25,2))+2*x**25/(25*(1-x*x))
    assert loghi<F('.824')
    I=F('.824')+1/a+1/(2*a*a)-4
    assert 96*F('4.39')*I<2310
    assert (F('.00093659')-F('.0008')-F('.0000529'))**2>2310*F(4,10**12)/F('1.32')
    print("C15 and 2C upper bounds (printed in thousandths)",-((-1000*c)//1),-((-1000*96*F('4.39')*I)//1))
    # Finite even-difference Euler majorization and twin-series normalization.
    primes0=(3,5,7,11,13,17,19,23)
    r=F(1);model=F(1);twin=F(2)
    for p in primes0:
        B,G=pairfactor(p)
        r*=B**s+(F(p-1,p-2)*G**s-B**s)/p
        twin*=F(p*(p-2),(p-1)**2)
        model*=((p-2)*B**s+G**s)/(p-1)
    assert twin*r==2*model
    tot=0
    for a0 in range(2,2401,2):
        tot+=prod(F(p-1,p-2)*pairfactor(p)[1]**s if a0%p==0 else pairfactor(p)[0]**s for p in primes0)
        assert tot<=r*(a0//2)
    print("even Euler prefixes",1200)
def tv(q):
    return sum(abs(x-y) for x,y in zip(q,q[1:]))
def finite():
    cases=0
    for n in range(2,8):
        for q in permutations((2,3,5,7,11,13,17)[:n]):
            z=tv(q)
            for k in range(1,n):
                d=sum(abs(q[i]-q[y]) for i in range(n) for y in range(i+1,min(n,i+k+1)))
                assert d<=k*(k+1)*z//2
                cases+=1
    print("rank-variation checks",cases)
def test():
    X=2**20;W=15;K=11;A=8*W*K
    ps=primes(2*X+2)
    first=next(m for m in range(2,isqrt(2*X)+1) if ps[m] and m**200>X**61)
    B=2*X//(1<<(first.bit_length()-1))
    qs=[q for q in range(2,B+1) if ps[q]]
    rng=Random(20261214)
    pieces={};pi=[]
    for i in range(W):
        y=[q for q in qs if q%W==i]
        for j in range(0,len(y),K):
            v=y[j:j+K];rng.shuffle(v)
            for q in v:pieces[q]=(i,j)
            pi+=v
    assert sorted(pi)==qs
    # Every numeric prefix. Removing the largest value preserves relative order.
    a=pi[:];worst=F(0)
    for q in reversed(qs):
        t=tv(a)
        assert t<=(K+3)*W*q<=A*q
        worst=max(worst,F(t,q));a.remove(q)
    print("W,K,A,prefixes,worst ratio",W,K,A,len(qs),worst)
    rank={v:i for i,v in enumerate(pi)}
    for h in (-2,2):
        outputs=[]
        for mixed in (False,True):
            rows=[];T=S0=R0=0
            for m in range(first,isqrt(2*X)+1):
                if not ps[m]:continue
                lo=max(m,X//m)
                nums=qs[br(qs,lo):br(qs,2*X//m)]
                if mixed:nums.sort(key=rank.get)
                hits=[i for i,q in enumerate(nums) if ps[m*q+h]]
                T+=len(hits)
                if mixed:
                    chunks=[]
                    for _,group in groupby(range(len(nums)),lambda i:pieces[nums[i]]):
                        u=list(group);assert len(u)<=K
                        if gcd(m*nums[u[0]]+h,W)==1:
                            S0+=len(u);R0+=1
                            chunks.append([i for i in u if ps[m*nums[i]+h]])
                    assert sum(chunks,[])==hits
                else:
                    assert tv(nums)<=2*X//m
                    chunks=[hits]
                rows.append((hits,chunks))
            data=[]
            for j in (2,3,4):
                for k in (1,2,5,11):
                    R=S=D=0
                    for hits,groups in rows:
                        take=[z for g in groups for z in pack(g,j,k)][::2]
                        assert all(v+1<x for (_,v),(x,_) in zip(take,take[1:]))
                        for u,v in take:
                            t=br(hits,v)-bl(hits,u)
                            assert t==j and v-u<=(j-1)*k
                            R+=1;S+=v+1-u;D+=t
                    if j==2 and k==5:data.append((R,S,D))
            outputs.append((T,R0 if mixed else None,S0 if mixed else None,data))
        assert outputs[0][0]==outputs[1][0]=={-2:5546,2:5502}[h]
        print("h, rows; (T, chunks, positions, packing j2 k5 R/S/D) natural, mixed",h,len(rows),outputs)
if __name__=="__main__":c15();finite();test()

