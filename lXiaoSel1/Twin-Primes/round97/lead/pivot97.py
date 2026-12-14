"""R97w finite checks: whole-divisor pivot, stopped cells, simplex factorial.
These tests neither assert a sieve asymptotic nor sample either nested proxy.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import prod,isqrt
out=sha256()
def put(*row):
    print(*row)
    out.update(repr(row).encode())
def subsets(a):
    for i in range(len(a)+1):
        yield from combinations(a,i)
def model():
    primes=(3,5,7,11,13,17,19,23,29,31,37)
    denom=prod(p-1 for p in primes)
    Y=19
    X=2**20
    err=abs0=pos=0
    anchors=stops=unread=overlap=0
    for p in primes:
        if not 3<p<=Y:continue
        rest=tuple(q for q in primes if q>p)
        pre=prod(q-2 for q in primes if q<p)
        for d in subsets(rest):
            D=prod(d)
            if not (D**2<X<=(D*p)**2):continue
            anchors+=1
            base=pre*prod(q-1 for q in rest if q not in d)
            for K in range(1,6):
                expected=Counter()
                other=Counter()
                for S in subsets(tuple(q for q in rest if q not in d)):
                    sup=tuple(sorted((p,)+d+S))
                    rec=tuple(q for q in sup if q<=Y)[:K]
                    w=pre*prod(q-2 for q in rest if q not in sup)
                    expected[rec]+=w
                    other[rec]+=w*(prod(sup)%3)
                assert sum(expected.values())==base
                for rec,w in expected.items():
                    Z=Y if len(rec)<K else rec[-1]
                    u=tuple(q for q in d if q<=Z)
                    t=tuple(q for q in d if q>Z)
                    assert set(u)<=set(rec[1:])
                    y,t2=prod(u),prod(t)
                    assert y*t2==D
                    assert (y*t2)**2<X<=(p*y*t2)**2
                    assert rec[0]==p and p not in u
                    stops+=1; unread+=bool(t);overlap+=bool(u)
                    assert w==prod(q-2 for q in primes if q<=Z and q not in rec)*prod(
                        q-1 for q in primes if q>Z and q not in t)
                e=sum(other.values())-base
                ab=sum(abs(w-other[rec]) for rec,w in expected.items())
                po=sum(max(0,other[rec]-w) for rec,w in expected.items())
                assert ab==2*po-e
                err+=e;abs0+=ab;pos+=po
    assert anchors and overlap and unread and abs0==2*pos-err
    put('anchors/stops/unread/overlap/perturbation',anchors,stops,unread,overlap,abs0)
def simplex():
    # exp(v)-weighted tail integrated against Exp(1) equals this truncated sum
    # for a shift <= 2 since integral_0^1 (exp(t)-1)dt/t <= e-1.
    n=0
    from math import comb,factorial
    for C in (F(0),F(1,2),F(1),F(7,5),F(2)):
        for i in range(65):
            value=sum(comb(i,k)*C**(i-k)*factorial(k) for k in range(i+1))/factorial(i)
            assert value==sum(C**k/factorial(k) for k in range(i+1))<8
            n+=1
    put('factorial integral identities',n)
def integer():
    X=2**17;Y=47
    sp=list(range(2*X+3))
    for p in range(2,isqrt(2*X+2)+1):
        if sp[p]!=p:continue
        for n in range(p*p,2*X+3,p):
            if sp[n]==n:sp[n]=p
    def factors(n):
        ans=[]
        while n>1:
            p=sp[n]; ans.append(p);n//=p
        return tuple(ans)
    for h in (-2,2):
        N=rep=comp=miss=term=ds=0
        counts=Counter()
        pivot=Counter()
        for n in range(X+1,2*X,2):
            if sp[n+h]!=n+h:continue
            N+=1
            fac=factors(n)
            P=tuple(sorted(set(fac)))
            p=P[0]
            rep+=len(fac)!=len(P)
            s=tuple(q for q in fac if q<=Y)
            dprimes=[(prod(U),(-1)**len(U),U) for U in subsets(P[1:])]
            A=sum((-1)**len(U) for U in subsets(P) if prod(U)**2<n)
            assert A==sum(b for d,b,U in dprimes if d*d<n<=(p*d)**2)
            comp+=not s
            if not s or len(fac)!=len(P):continue
            for K in range(1,5):
                rec=s[:K]
                Z=Y if len(rec)<K else rec[-1]
                for d,b,U in dprimes:
                    hit=d*d<n<=(p*d)**2
                    frozen=d*d<X<=(p*d)**2
                    miss+=hit!=frozen
                    if not hit:continue
                    u=prod(q for q in U if q<=Z);t=d//u
                    assert prod(rec[1:])%u==0
                    assert (t==1 or sp[t]>Z)
                    pivot[(K,rec)]+=b;ds+=1
                counts[(K,rec)]+=A
                term+=len(rec)==K
            out.update(repr((n,A,fac)).encode())
        assert counts==pivot
        put('shift',h,N,rep,comp,term,ds,miss,len(counts),sum(map(abs,counts.values())))
if __name__=='__main__':
    model()
    simplex()
    integer()
    print('sha256',out.hexdigest())
