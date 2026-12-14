"""LD57: exact finite shape tests and constant bounds; no analytic transfer assumed here."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement,product
from math import prod,isqrt
from true56 import tuples

T=6*10**12
D=T//10**6
r=D+6
e5=3   # five times epsilon in this grid
assert F(r,T)==F(1,10**6)+F(1,10**12)

def bad(xs,r):
    x,y,z,v=xs[:4]
    if x>=T//6-2*r and z<=T//6+5*r:return "A"
    if len(xs)>4:return None
    if T//6-2*r<=x<=T//6+5*r and abs(y-T//4)<=6*r and abs(x+v-T//2)<=r:return "B"
    if x>=T//4-5*r:return "C"
    if T//6-2*r<=x and 14*x<=3*T+14*r and y-x+v-z<=2*r:return "D"

def route(xs):
    x,y,z,v=xs[:4]
    def prop(s,t):
        assert s+t>T//2+r and 100*(s+t)<=61*T+200
        assert 100*(4*s+t)<=127*T+200 and 1000*t<=445*T+2000
    def lem(s,t):
        assert s+t>T//2+r and 35*(s+t)+7*e5<20*T
        assert s<=t<=3*s
    assert sum(xs)-T in (0,1) and sorted(xs)==list(xs) and 1000*x>165*T
    b=bad(xs,r)
    if b:
        assert bad(xs,2*r)
        return b
    if x<T//6-2*r:
        assert 12*x+24*D<2*T
        return "short"
    assert x+y+z>T//2+r
    if 100*(x+y+z)<=61*T:
        prop(x,y+z);return "abc"
    assert len(xs)==4
    if x+v>T//2+r:
        prop(x,v);return "av"
    if x+v<T//2-r:
        lem(y,z);return "bz"
    if y+v>T//2+r:
        assert 10*(3*v+2*y)+2*e5<15*T and 5*(3*v+4*y)+2*e5<10*T
        assert 5*(2*v+5*y)+2*e5<10*T
        return "bv"
    assert y-x+v-z<=2*r and 14*x>3*T+14*r
    lem(z,v);return "zv"

def grid():
    a=Counter()
    for k in (4,5,6):
        for parts in tuples(1000,166,k):
            a[route(tuple(i*(T//1000) for i in parts))]+=1
    print("ranks",sum(a.values()),dict(a))
    b=Counter()
    for seed in ((2,2,2,6),(2,3,3,4),(2,2,4,4),(3,3,3,3),(2,2,2,2,4),(2,2,2,2,2,2)):
        k=len(seed)
        for ds in product(range(-6,7),repeat=3):
            for end in (0,1):
                cells=[s*(T//12) for s in seed]
                for j,t in enumerate(ds):cells[j]+=r*t
                cells[-1]+=end-r*sum(ds)
                b[route(sorted(cells))]+=1
    print("corner tests",sum(b.values()),dict(b))
    assert set(a+b)==set("ABCD")|{"short","abc","av","bz","bv","zv"}

def log_bounds(t):
    s=(t-1)/(t+1)
    low=2*sum(s**(2*i+1)/(2*i+1) for i in range(30))
    return low,low+2*s**61/(61*(1-s*s))

def primes(x):
    A=bytearray([1])*(x+1)
    A[0]=A[1]=0
    for p in range(2,isqrt(x)+1):
        if A[p]:A[p*p::p]=bytes((x-p*p)//p+1)
    return A

def constants():
    lo,hi=log_bounds(F(3,2));lo=44+96*lo;hi=44+96*hi
    N=1000
    A=primes(N)
    C=prod((1+F(1,p*(p-1))) for p in range(3,N+1) if A[p])/2
    # Euler tail <= exp(1/N) <= 1/(1-1/N)
    upper=hi*2*log_bounds(F(2))[1]*C*F(N,N-1)
    assert F(82924,1000)<lo<hi<83 and upper<75
    print("principal coefficients, lower/upper *10^12",int(lo*10**12),int(hi*10**12)+1,int(upper*10**12)+1)

def chord():
    # Tests arbitrary nonmonotone upper polynomials, no actual sieve input assumed.
    count=0
    for target in range(3):
        for v in product(range(3),repeat=3):
            for f in combinations_with_replacement(range(6),3):
                u=[target+x for x in v]
                rhs=u[0]*f[0]+sum((u[i]-u[i-1])*f[i]+v[i-1]*(f[i]-f[i-1]) for i in (1,2))
                assert rhs==u[2]*f[2]-target*(f[2]-f[0])>=target*f[0]
                count+=1
    print("telescope cases",count)

def transpose():
    X=2**14;A=primes(2*X)
    for h in (-2,2):
        t=0
        for Q in (74,99,129,160,256,334):
            J=Q+3*Q//4
            left=sum(A[m] for q in range(Q+1,J+1) if q%2 for m in range(h+q*((X-h)//q+1),2*X+1,q))
            right=0
            for b in range(1,(2*X-h)//Q+1,2):
                lo=max(X,Q*b+h);hi=min(2*X,J*b+h)
                right+=sum(A[m] for m in range(h+b*((lo-h)//b+1),hi+1,b))
            assert left==right
            t+=left
        print("shift / sums",h,t)
if __name__=="__main__":
    constants()
    grid()
    chord()
    transpose()