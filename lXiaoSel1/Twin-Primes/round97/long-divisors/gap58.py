"""LD58 exact finite checks. These do not prove any distribution theorem."""
from fractions import Fraction as F
from math import prod
from collections import Counter
from nested57 import primes,log_bounds

def omega(N=2**17,B=10**18):
    # lower,upper integers enclose B*N*t*omega(t), t=i/N, N<=i<=5N.
    # On [1,infinity) omega is 1-Lipschitz; use left limits with error 1/N.
    C=[(B*N,B*N)]*(N+1)
    lo=hi=B*N
    for i in range(2*N,5*N):
        a,b=C[i-2*N]
        lo+=a//(i-N)-(B+N-1)//N
        hi+=(b+i-N-1)//(i-N)+(B+N-1)//N
        C.append((lo,hi))
    return F(lo,5*N*B),F(hi,5*N*B)

def constants():
    wl,wh=omega()
    assert F(56144,100000)<wl<wh<F(56147,100000)
    lo,hi=log_bounds(F(3,2));lo=44+96*lo;hi=44+96*hi
    N=10000
    A=primes(N)
    C=prod(1+F(1,p*(p-1)) for p in range(3,N+1) if A[p])/2
    lower=lo*40*log_bounds(F(2))[0]*C*wl
    upper=hi*40*log_bounds(F(2))[1]*C*F(N,N-1)*wh
    assert 835<lower<upper<838
    print("omega5 and odd constant: intervals *1e10",
        int(wl*10**10),int(wh*10**10)+1,
        int(lower*10**10),int(upper*10**10)+1)

def ranges():
    cases=0
    for i in range(1,1001):
        d=F(i,10**9)
        for e in (d*d/2,d**3,d**4):
            a=2*d-e;b=2*d+e;v=F(1,10)-2*d
            assert a>0 and 2*b<v and F(1,2)+d<6*v
            gap=e/5
            for u,w in ((a,F(1,2)-d),(b,F(1,2)+d-b),(v,F(1,2)+d-v)):
                assert u+2*w<1-gap and 12*u+7*w<4-gap and 20*u+19*w<10-gap
                cases+=1
    print("Maynard exponents",cases)

def divs(k):
    A=[1];j=2
    while j*j<=k:
        if k%j==0:
            A.append(j)
            if j*j<k:A.append(k//j)
        j+=1
    if k>1:A.append(k)
    return sorted(A)

def test():
    X=2**16
    P=primes(2*X)
    for h in (-2,2):
        checks=Counter()
        for Q,R,Y,a in ((648,5,29,3),(932,6,37,4),(1300,8,67,5),(2000,9,83,6)):
            # disjoint mathematical sanity checks: R lower witness, Y upper, a<R truncation.
            # finite cutoffs need not have asymptotic exponents!
            assert 2*R<R*R<=Y and a<R
            J=Q*7//4
            direct=Counter()
            for d in range(Q+1,J+1):
                if d%2==0:continue
                l=divs(d)
                hit=sum(P[m] for m in range(d*((X-h)//d+1)+h,2*X+1,d))
                for r in l:
                    if r<=a:direct[r]+=hit
                little=d
                for p in l:
                    if P[p] and p>Y:
                        while little%p==0:little//=p
                gap=not any(R<=e<=Y for e in l)
                assert gap==(little<R)
                if gap:
                    checks["gap"]+=1
                    if little>a:
                        checks["edge"]+=1
                    else:
                        checks["core"]+=1
                    for z,kind in ((1,0),(2,0),(3,0),(2,1),(4,2)):
                        def g(m):
                            ds=divs(m)
                            ps=[p for p in ds if P[p]]
                            if kind==2:return len(ds)**2
                            if kind==1:return z**len(ps) if all(m%(p*p)!=0 for p in ps) else 0
                            return z**len(ps)
                        coeff={}
                        for r in divs(little):
                            coeff[r]=g(r)-sum(b for p,b in coeff.items() if r%p==0)
                        assert sum(coeff.values())==g(little)
                        val=sum(b for p,b in coeff.items() if p<=a)
                        assert little>a or val==g(little)
                        assert abs(val-g(little))<=sum(abs(b) for b in coeff.values())
                        assert g(little)*g(d//little)==g(d)
                        checks["inversion"]+=1
            for r in range(1,a+1,2):
                num=0
                for t in range(1,(2*X-h)//Q+1,2):
                    lo=max(X,Q*t+h);hi=min(2*X,J*t+h)
                    step=r*t
                    num+=sum(P[m] for m in range(step*((lo-h)//step+1)+h,hi+1,step))
                assert direct[r]==num
                checks["switch"]+=1
                checks["pairs"]+=num
        print(h,dict(checks))

if __name__=="__main__":
    constants()
    ranges()
    test()