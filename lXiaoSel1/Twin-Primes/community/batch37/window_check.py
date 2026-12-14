"""B37; py -3 -B window_check.py. Standard library. Assertions required.
The finite examples use smaller labels, NOT the asymptotic exponent box.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, log, prod, lcm, isclose
assert __debug__

def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))
def primes(a,b):
    return [p for p in range(a,b+1) if prime(p)]

@lru_cache(None)
def fact(n):
    assert n>0
    t={}
    d=2
    while d*d<=n:
        while n%d==0:
            n//=d
            t[d]=t.get(d,0)+1
        d+=1
    if n>1:
        t[n]=1
    return t
def divisors(n):
    a=[1]
    for p,e in fact(n).items():
        a=[j*p**i for j in a for i in range(e+1)]
    return a
def mu(n):
    f=fact(n)
    return (-1)**len(f) if all(e==1 for e in f.values()) else 0
def phi(n):
    return prod((p-1)*p**(e-1) for p,e in fact(n).items())
def rt(d,n):
    return F(mu(d)*sum(i*mu(d//i) for i in divisors(d) if n%i==0),phi(d))
def base(p,r,b,t):
    # p' = b, r' = t.
    assert len({p,r,b,t})==4 and min(p,b)>abs(r-t) and min(p,r,b,t)>3
    u=2*pow(r,-1,p)%p
    v=2*pow(t,-1,b)%b
    s=u+p*((v-u)*pow(p,-1,b)%b)
    assert (r*s-2)%p==(t*s-2)%b==0
    return s
def predicted(ell,p,r,b,t):
    if ell==2:return (F(0),)*3
    if ell==3:return F(1,2),F(1,2),F(int((r-t)%3==0),2)
    return (F(ell not in (r,b),ell), F(ell not in (p,t),ell),
            F(int((r-t)%ell==0),ell))
def local(ell,p,r,b,t):
    s=base(p,r,b,t)
    out=[0,0,0,0]
    for i in range(lcm(6,ell)):
        x=s+p*b*i
        if gcd(x,6)>1: continue
        e,f=(r*x-2)//p%ell==0,(t*x-2)//b%ell==0
        out[0]+=1;out[1]+=e;out[2]+=f;out[3]+=e*f
    a,d,c=(F(j,out[0]) for j in out[1:])
    assert (a,d,c)==predicted(ell,p,r,b,t)
    g=(d-c)/(1-a)
    want=(F(0) if ell in (2,p,t) else F(int((r-t)%3!=0)) if ell==3 else
          F(1,ell) if ell in (r,b) else F((r-t)%ell!=0,ell-1))
    assert g==want
    assert (1-a-d+c)*ell**2/(ell-1)**2 == (1-a)*ell/(ell-1)*(1+(1-ell*g)/(ell-1))
    return a,d,c
def shape():
    sets=[(47,13,53,43),(17,5,19,11),(29,17,31,19),(37,19,41,13),
          (61,7,67,43),(47,7,53,37)]
    m=0
    for args in sets:
        for ell in primes(2,79):
            local(ell,*args)
            m+=1
    print('local conditional distributions',m)
    return sets
def conv(args,D=34):
    # Dirichlet convolution coefficients of the two signed divisibility events.
    js={p:local(p,*args) for p in primes(2,D)}
    def j(n,m):
        f,g=fact(n),fact(m)
        s=F(1)
        for p in f.keys()|g.keys():
            a,b,c=js[p]
            i,k=int(p in f),int(p in g)
            s*=1-a*p*i-b*p*k+c*p*p*i*k
        return s/(n*m)
    tab={(d,e):j(d,e) for d in range(1,D+1) for e in range(1,D+1)}
    for d,e in tab:
        truth=F(mu(d)*mu(e))
        for p in fact(d*e):
            a,b,c=js[p]
            truth*=c if d%p==e%p==0 else a if d%p==0 else b
        inv=sum(tab[d//u,e//v]*F(mu(u)*mu(v),u*v) for u in divisors(d) for v in divisors(e))
        assert truth==inv
    return len(tab)
def periodic(args,Z):
    p,r,b,t=args
    if min(args)<=Z:return 0
    s=base(*args)
    N=lcm(6,*range(1,Z+1))
    R=[sum(rt(d,x) for d in range(1,Z+1)) for x in range(N)]
    left=F(0)
    for i in range(N):
        x=s+p*b*i
        if gcd(x,6)==1:
            left+=R[((r*x-2)//p)%N]*R[((t*x-2)//b)%N]
    right=F(0)
    for f in range(1,Z+1):
        if not mu(f) or gcd(f,6)!=1:continue
        h=prod(F(ell*int((r-t)%ell==0)-1,(ell-1)**2) for ell in fact(f))
        small=F(0)
        for i in range(6):
            x=s+p*b*i
            if gcd(x,6)==1:
                small+=prod(sum(rt(d,q) for d in (1,2,3,6) if d*f<=Z)
                            for q in ((r*x-2)//p,(t*x-2)//b))
        right+=h*small/6
    assert left==right*N
    return 1
def units():
    cnt=0
    for f in range(1,301):
        if not mu(f) or gcd(f,6)>1: continue
        for r in (307,311):
            for res in (1,2):
                a=[prod(F(p*int((r-u)%p==0)-1,(p-1)**2) for p in fact(f))
                   for u in range(3*f) if u%3==res and gcd(u,f)==1]
                assert len(a)==phi(f) and sum(a)==F(1,phi(f)**2)
                cnt+=1
    return cnt
def rates():
    # Exponents multiplied by 1000. The two equality cases have no power margin.
    assert 2*(20+160+230)<1000-160==2*(20+160+240)
    assert 20+2*160+2*329<1000==20+2*160+2*330
    assert 160+425+20+1000<2000
    print('BV and Gram endpoint costs',410,509,1998)
def toy(X):
    ps=primes(37,73)
    rs=primes(7,31)
    groups=defaultdict(list)
    @lru_cache(None)
    def val(v):
        def parts(D):
            terms=[(d,mu(d)*log(v//d)/log(v)) for d in divisors(v)]
            return sum(x for d,x in terms if d<=D),sum(x for d,x in terms if d>D)
        T,U=parts(8)
        A,B=parts(13)
        f=fact(v)
        J=int(prime(v))
        c=1/next(iter(f.values())) if len(f)==1 else 0
        assert abs(T+U-c)+abs(A+B-c)<1e-8
        if J:assert abs(A-1)+abs(B)<1e-8
        return J,A-T,B,J-A,c-J
    for p in ps:
        for r in rs:
            q=X//p+1
            q+=(-2*pow(p,-1,r)-q)%r
            for q in range(q,2*X//p+1,r):
                s=(p*q+2)//r
                assert p*q+2==r*s
                if gcd(s,6)>1:continue
                groups[s].append((p,r,val(q)))
    kept=hits=0
    gram=star=omit=0.
    for s,block in groups.items():
        gram+=s*sum(v[1] for p,r,v in block)**2
        for p,r,v in block:
            for b,t,w in block:
                z=s*v[1]*w[1]
                assert abs(v[3]*w[3]-(v[2]-v[4])*(w[2]-w[4]))<1e-8
                if p!=b and s*(r-t)**2>X:
                    star+=z
                    kept+=1
                    hits+=v[0]*w[0]
                else:omit+=z
    assert kept and hits and isclose(gram,star+omit,rel_tol=1e-9,abs_tol=1e-7)
    print('scaled toy X, integer fibres, separated pairs, double q-prime hits',X,len(groups),kept,hits)
if __name__=='__main__':
    rates()
    sets=shape()
    print('double convolution coefficients',sum(map(conv,sets)))
    print('Ramanujan pairs',sum(periodic(t,z) for t in sets for z in range(3,11)))
    print('CRT conditional means',units())
    for X in (250000,1000000):toy(X)
