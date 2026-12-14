"""R97t/u: deterministic finite checks; no distribution theorem is tested here."""
from math import comb, isqrt, prod, factorial
from fractions import Fraction as F
from itertools import product
from collections import Counter
from hashlib import sha256

def packet(ns,m):
    u=[]; v=[]
    for i,n in enumerate(ns):
        k=2*(m+i)
        u.append(sum((-1)**j*comb(n,j) for j in range(k+1)))
        v.append(comb(n,k+1))
    return prod(u),sum(x*prod(u[:i]+u[i+1:]) for i,x in enumerate(v))

def telescopes():
    # I, U-V' and U; there is no assumed nesting of U.
    count=up=down=tests=0
    for ns in product(range(14),repeat=3):
        I=int(sum(ns)==0)
        UV=[packet(ns,m) for m in range(1,7)]
        count+=1
        for u,v in UV:
            assert 0<=u-I<=v
        for (u,v),(a,b) in zip(UV,UV[1:]):
            assert abs(u-a)<=v+b
            up+=int(a>u);down+=int(a<u)
        for m0 in [0,1,3]:
            u0,v0=UV[m0]
            # Test I, U_0-I and I-U_0+V'_0 with nested output weights.
            for s,C in [(1,0),(-1,u0),(1,v0-u0)]:
                R=s*I+C
                assert R>=0
                lo=[C+s*u-(v if s>0 else 0) for u,v in UV[m0:]]
                hi=[C+s*u+(v if s<0 else 0) for u,v in UV[m0:]]
                assert all(x<=R for x in lo) and all(x>=R for x in hi)
                for k in range(len(lo)+1):
                    Z=[int(i>=k) for i in range(len(lo))]
                    cost=Z[-1]*hi[-1]-sum((Z[i+1]-Z[i])*lo[i] for i in range(len(lo)-1))
                    assert cost>=Z[0]*R
                    tests+=1
    assert up and down
    print("upper/product, increasing, decreasing, transfer",count,up,down,tests)

def slots():
    # Unit: 10^-8, r may be negative, v is an actual slot width.
    a=10000; ok=neg=cap=0
    for c,b,v,r in product([1,2,5,11,63,101,156,311],[0,3,4700,10000,4000000,4166666],
                           [0,3,911,9900,35000,200000],[-10000,-5300,-44,0,157,2500,18550,47123100]):
        d=F(2*r+v,2); l=d//c
        if l<32: continue
        m=min(l//16,a//(16*c))
        z=(4*m+6)*c
        x=b+v
        y=F(10**8-b,2)-r-v+z
        assert 2*z<=min(d,a)
        assert y>=0 and x+2*y<=10**8-32*c
        assert 12*x+7*y<388000000 and 20*x+19*y<997000000
        ok+=1;neg+=r<0;cap+=m==a//(16*c)
    print("Maynard grid, past, capped",ok,neg,cap)

def binomial(z,k):
    return prod(z-j for j in range(k))/F(factorial(k))

def delay():
    # Independent coefficients for J: expand exp(z * sum (-w)^m /(-m m!))
    # then invert each power w^{n-z-1}, factoring out exp(-gamma z)/Gamma(1+z).
    count=0
    for z in [F(n,6) for n in range(-24,25)]:
        E=[F(1)];a=[F(1)]
        for n in range(1,18):
            E.append(z/n*sum((-1)**(m+1)*E[n-m]/factorial(m) for m in range(1,n+1)))
            a.append(-z/n*sum((-1)**(n-i)*binomial(z-i,n-i)*a[i] for i in range(n)))
            assert a[n]==E[n]*prod(z-i for i in range(n))
            count+=1
        assert a[1]==z*z
        assert a[2]==z*z*(z-1)*(2*z-1)/4
        if z==1:assert not any(a[2:])
    print("delay coefficients",count)

def arithmetic():
    X=1<<18
    N=2*X+2
    lp=list(range(N+1))
    for p in range(2,isqrt(N)+1):
        if lp[p]==p:
            for i in range(p*p,N+1,p):
                if lp[i]==i: lp[i]=p
    def factor(n):
        f=Counter()
        while n>1:
            p=lp[n];f[p]+=1;n//=p
        return f
    # Toy Y=19, upper band extends to 2*sqrt(n); cuts by actual n.
    digest=sha256()
    for h in (-2,2):
        z=Counter();stats=Counter();least=Counter()
        for n in range(X+1,2*X+1,2):
            if lp[n+h]!=n+h:continue
            stats["rows"]+=1
            ps=factor(n)
            if min(ps)<=19: continue
            stats["rough"]+=1
            if max(ps.values())>1:
                stats["repeat"]+=1
                continue
            p=min(ps)
            divisors=[(1,0)]
            for l in sorted(ps):
                divisors+=[(l*d,i+1) for d,i in divisors]
            A=sum((-1)**i for d,i in divisors if d*d<n)
            S=sum((-1)**i for d,i in divisors if d%p and d*d<n<(p*d)**2)
            assert A==S
            if len(ps)%2==0: assert A==0
            if n==p:
                assert A==1
                stats["twins"]+=1
            else:
                least[p]+=A
            lo=[d for d,i in divisors if d*d<n<=4*d*d]
            hi=[d for d,i in divisors if n<d*d<=4*n]
            assert sorted(lo)==sorted(n//d for d in hi)
            for d,i in divisors:
                if d*d<n:z[i]+=1
            stats["passes"]+=len(hi)
            digest.update(("%s:%s:%s:%s:%s:%s\n"%(h,n,p,len(ps),A,len(hi))).encode())
        D=[sum(F(factorial(j),factorial(j-r))*(-1)**(j-r)*v
               for j,v in z.items() if j>=r) for r in range(3)]
        assert D[0]==stats["twins"]+sum(least.values())
        print(h,dict(stats),"D at -1",list(map(int,D)),"least abs",sum(map(abs,least.values())))
    print(digest.hexdigest())

if __name__=="__main__":
    telescopes()
    slots()
    delay()
    arithmetic()
