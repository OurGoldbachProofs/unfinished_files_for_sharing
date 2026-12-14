"""Finite substitution of actual dyad counts, not a proof of a limiting bound.
Python >= 3.9, standard library only. Run with -B; no files modified.
Dyad X=2^17, finite divisor cutoff D=316, high prime q=257.
T, S and f use exact doubled integers. Gamma, log weights are diagnostics.
"""
from math import isqrt, log, gcd, fsum, pi
from cmath import exp
from fractions import Fraction
from functools import lru_cache
from collections import Counter
X=2**17
L=log(X)
D=7*isqrt(X)//8
J=int(D/L)
N=2*X+2
H=2*.6601618158468695739*X/L**2 # decimal scaling only
m0=-1+log(.54/.46)+.5*log(.17/.83*.839/.161*.46/.54*.794/.206)
spf=list(range(N+1))
for i in range(2,isqrt(N)+1):
    if spf[i]==i:
        for n in range(i*i,N+1,i):
            if spf[n]==n:spf[n]=i
def prime(n):return n>1 and spf[n]==n
@lru_cache(None)
def fac(n):return tuple() if n==1 else (spf[n],)+fac(n//spf[n])
def mu(n):
    f=fac(n)
    return 0 if len(set(f))!=len(f) else (-1)**len(f)
def gam(n):
    f=fac(n)
    return log(f[0])/L if len(set(f))==1 else 0.
@lru_cache(None)
def w2(p):
    if p>isqrt(2*X):return 2
    z=p**1000
    if z<=X**161 or X**170<z<=X**206:return 0
    return 1 if z<=X**460 else 2
def divisors(f):
    a=[1]
    for p,e in Counter(f).items():
        a=a+[d*p**k for k in range(1,e+1) for d in a]
    return a
def f2(n):
    f=fac(n)
    return -2 if len(f)==1 else w2(f[0]) if len(f)==2 and f[0]!=f[1] else 0
def cuts(p,G):
    return p<=(J if G else isqrt(X))
@lru_cache(None)
def coeff(d,G):
    c2=-2*mu(d)
    a=-mu(d)
    for p in set(fac(d)):
        if cuts(p,G):
            t=w2(p)*mu(d//p)
            c2+=t
            a+=t*.5/(1-log(p)/L)
    return c2,a
def evaluate(n,G):
    f=fac(n)
    T=0
    low=[]
    high=[]
    for d in divisors(f):
        c,a=coeff(d,G)
        t=a*log(n//d)/L
        if d==n:assert t==0.
        if d<=D:
            T+=c
            low.append(t)
        else:high.append(t)
    S=T if f[-1]*D<=2*X else 0
    if f[-1]*D>2*X:
        m=n//f[-1]
        assert m<D and f[-1]>D
        b=-2 if m==1 else w2(m) if prime(m) and cuts(m,G) else 0
        assert T==b
        if not G:assert T==f2(n)
    low,high=fsum(low),fsum(high)
    rhs=-gam(n)+fsum(w2(p)/2/(1-log(p)/L)*gam(n//p) for p in set(f) if cuts(p,G))
    assert abs(low+high-rhs)<1e-12
    if prime(n):assert S==high==0
    return T,S,low,high,rhs
print('X D Z J H m=',X,D,Fraction(2*X,D),J,round(H,7),round(m0,9))
for h in [2,-2]:
    hit=[n for n in range(X+1,2*X+1) if prime(n+h)]
    ft=sum(f2(n) for n in hit)
    print('h,hit,#twins,f2,proxy=',h,len(hit),sum(prime(n) for n in hit),ft,round(ft/(2*H)-m0,8))
    for G in (False,True):
        a=[evaluate(n,G) for n in hit]
        T,S=sum(r[0] for r in a),sum(r[1] for r in a)
        low,high,both=(fsum(r[i] for r in a)/H for i in range(2,5))
        print('guard',G,'2T,2S,2transition',T,S,ft-T+S,'T/H,S/H,logShort/H,logLong/H,logTotal/H',*(round(v,8) for v in (T/(2*H),S/(2*H),low,high,both)))
        assert abs(low+high-both)<1e-12
    # Uploaded two-positive-weights gate; no asymptotics assumed
    z=[n for n in hit if spf[n]**5>X]
    counts=Counter(len(fac(n)) for n in z)
    az=sum(Fraction(4,4**k)-Fraction(1,2**k) for n in z for k in [len(fac(n))])
    assert az==sum((Fraction(4,4**k)-Fraction(1,2**k))*counts[k] for k in counts)
    # Signed fixed shift with t=1 and t=1/2 as in the community statement;
    # for h=+2 the prime is n+2 and its companion is n, i.e. shift -2.
    lam=sum((-1)**len(fac(n)) for n in hit)
    damp=sum(Fraction(-1,2)**len(fac(n)) for n in hit)
    print('rough5',sorted(counts.items()),'Az',az,'lambda',lam,'damp',damp)
    # Z_8 atomic f' decomposition. Finite X here satisfies X^(.161*2+.46) < X,
    # but X^(.161+2*.46)>2X, X^(7*.161)>2X, and X^(.46*2)<X.
    assert X**1081>(2*X)**1000 and X**1127>(2*X)**1000
    for n in hit:
        f=fac(n)
        ok=mu(n)!=0 and all(w2(p)>0 for p in f)
        s=sum(w2(p)==1 for p in f)
        assert f2(n)==(mu(n)*(2 if s==0 else 1 if s==1 else 0) if ok else 0)
    # RCI equality-bound check with the true tester on Y_.161, Dcomp=Y_.2.
    from_y=[i for i in range(X+1,2*X+1) if spf[i]**1000>X**161]
    c=[i for i in from_y if not prime(i)]
    Dcomp=[i for i in from_y if spf[i]**5>X]
    prob=lambda v: Fraction(sum(prime(i+h) for i in v),len(v))
    diff=prob(c)-prob(Dcomp)
    gap=prob(from_y)*len(from_y)/len(c)-prob(Dcomp)
    assert gap-diff==Fraction(sum(prime(n) for n in hit),len(c))
    print('RCI one-sided margin=',gap-diff,'=twinHits/#C, #C=',len(c))

# Complete numerator energy at beta=0 for high relative and product orders.
# This measures one finite row and no arc integral.
p=257
r=p-1
def center(v):
    s=sum(v[1:])
    return [0]+[r*x-s for x in v[1:]]
a=[0]*p
b=[0]*p
lp=[0.]*p
for n in range(X+1,2*X+1):
    if prime(n):
        a[n%p]+=1
        lp[n%p]+=log(n)
    b[n%p]+=f2(n)
a,b=center(a),center(b)
E1=Fraction(p*sum(i*i for i in a),r*r)
E2=Fraction(p*sum(i*i for i in b),4*r*r)
U=[z for z in range(1,p) if pow(z,4,p)==1]
assert len(U)==4
def cross(Z,W,h):
    s=sum(a[x]*b[(z*z*x-h*z*pow(w,-1,p))%p] for z in Z for w in W for x in range(1,p))
    return Fraction(p*s,2*r*r*len(Z)*len(W))
for h in (2,-2):
    full=cross([1],[1],h)
    ordinary=cross([1],U,h)
    slant=cross(U,[1],h)
    both=cross(U,U,h)
    dense=full-ordinary-slant+both
    edges=sum(1 for i in range(1,r) for j in range(1,r) if (i-j)%4 and (i+j)%4)
    print('dense',h,edges,'of',(r-1)**2,'full ord slant intersection kept',full,ordinary,slant,both,dense,'ratioSq',round(float(dense**2/E1/E2),10))
P=int(X**(1/3))
assert p>P and p*2*P < X
print('q P, prime log minor maximum:',p,P,round(max(abs(sum(t*exp(2j*pi*(j*u%p)/p) for j,t in enumerate(lp))) for u in range(1,p)),7))

