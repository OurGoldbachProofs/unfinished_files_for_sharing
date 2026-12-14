"""R97z.3. Finite checks of exact formulas, NOT tests of an asymptotic."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path
import runpy, sys

def oneblock(ps,i):
    c={}
    for bits in product(range(2),repeat=len(ps)):
        d=prod(p for p,x in zip(ps,bits) if x); w=sum(bits)
        if w<=2*i:c[d]=(-1)**w
    return c

def expectation():
    blocks=((3,5,7,11,13,17,19,23),(29,31,37,41))
    ps=sum(blocks,())
    rows=0; changes=Counter(); checks=0
    # Sample N=3 upper polynomials on two artificial blocks.
    for shared in ((),(3,41),(5,7,13,29),ps):
        g=lambda p:F(1,p if p in shared else p-1)
        tot=[0,0,0]; err=[0,0,0]
        for bits in product(range(2),repeat=len(ps)):
            w=prod(g(p) if x else 1-g(p) for p,x in zip(ps,bits))
            sizes=(sum(bits[:8]),sum(bits[8:])); I=int(not sum(sizes))
            last=0;Vold=0
            for i in (1,2,3):
                a,b=(sum((-1)**r*comb(s,r) for r in range(2*(i+j)+1))
                        for j,s in enumerate(sizes))
                U=a*b
                V=comb(sizes[0],2*i+1)*b+comb(sizes[1],2*i+3)*a
                assert 0<=U-I<=V
                Z=U if i==1 else V+Vold
                assert abs(U-last)<=Z
                changes[(i,(U>last)-(U<last))]+=1
                tot[i-1]+=w*U; err[i-1]+=w*V
                last,Vold=U,V
            assert abs(last-I)<=Vold
            rows+=1
        for i in (1,2,3):
            val=1
            for j,B in enumerate(blocks):
                poly=oneblock(B,i+j)
                val*=sum(v*prod(g(p) for p in B if d%p==0) for d,v in poly.items())
            assert val==tot[i-1]
            assert 0<=val-prod(1-g(p) for p in ps)<=err[i-1]
            checks+=1
    assert changes[(2,-1)] and changes[(2,1)]
    print("indicator rows, exact expectations, both signs",rows,checks,changes[(2,-1)],changes[(2,1)])

def harmonic():
    ps=(3,5,7,11,13,17,19,23,29,31)
    for p in ps:
        z=F(1,p*(p-1))
        assert (F(1,p)+z)/(1+z)==F(p,p*p-p+1)
        assert F(1,p)<F(p,p*p-p+1)<F(1,p-1)
    # independent local sum before release of d-congruence
    n=0
    for bits in product(range(2),repeat=len(ps)):
        M=prod(p for p,b in zip(ps,bits) if b)
        for p in ps:
            original=prod((q-1) for q,b in zip(ps,bits) if b)
            longer=prod(((q-1)*q if b else q-1) if q==p else ((q-1) if b else 1)
                       for q,b in zip(ps,bits))
            assert F(original,longer)==F(1,p if M%p==0 else p-1)
            n+=1
    print("phi conditional",n)

def free_sum():
    # Toy absolute release at n in (2^16,2^17]. Y=13, A in
    # {1,17,19}; two overlapping sets on m and B with direct CRT.
    X=1<<16
    counts=Counter()
    for h in (-2,2):
        for A in (1,17,19):
            for i in (1,2):
                def upper(x,p,I):
                    k=sum(x%l==0 for l in p)
                    return sum((-1)**j*comb(k,j) for j in range(2*I+1))
                def charge(n):
                    # genuine but finite output mask, no distribution assumed
                    return (3 if (n+h)%7==0 else 0)+(2 if (n+h)%29==0 else 0)
                Pr=(3,5,7,11,13,17,19); Pd=Pr[:5]
                T=oneblock(Pd,i); R=oneblock(Pr,1)
                z=0; u=0
                lo,hi=250//A,2000//A
                for B in range(lo+1,hi+1):
                    if B%2==0:continue
                    U=upper(B,Pr,1)
                    for m in range(X//(A*B)+1,2*X//(A*B)+1):
                        if m%2==0:continue
                        C=charge(A*B*m)
                        z+=C*U*upper(m,Pd,i)
                        u+=C*(min(B%p for p in Pr)>0)*upper(m,Pd,i)
                other=0
                for r,w in R.items():
                    for d,x in T.items():
                        for D in range(lo//r+1,hi//r+1):
                            if D%2==0: continue
                            b=A*r*D*d
                            S=sum(charge(n) for n in range((X//b+1)*b,2*X+1,b) if n%2==1)
                            other+=w*x*S
                            if S>0:
                                counts["live"]+=1
                                if d>1 and r*D%d==0:counts["shared"]+=1
                assert z==other and z>=u
                counts["combined"]+=z;counts["cases"]+=1
    assert counts["shared"]>0
    print("two releases",sorted(counts.items()))

if __name__=="__main__":
    expectation();harmonic();free_sum()
    ld=Path(__file__).resolve().parent.parent/"long-divisors"
    src=ld/"rough-window66.py"
    assert sha256(src.read_bytes()).hexdigest().startswith("2b1d492d")
    sys.path.insert(0,str(ld))
    runpy.run_path(str(src))["slope"]()

