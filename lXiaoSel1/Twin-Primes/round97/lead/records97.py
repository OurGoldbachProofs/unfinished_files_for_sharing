"""R97v finite checks only. No asymptotic or external-theorem tests."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import isqrt, prod

audit = sha256()
def emit(*row):
    print(*row)
    audit.update(repr(row).encode())
def betas(r,k0):
    b=[(1-r)*r**(j-1) for j in range(1,k0+1)]
    assert sum(b)+r**k0==1
    for j in range(k0+1):
        assert sum(b[j:])==r**j-r**k0
    return b
def subsets(S):
    for l in range(len(S)+1):
        yield from combinations(S,l)
def model():
    # All outcomes through Y; tail prime is included in some anchors.
    small=(3,5,7,11,13,17,19)
    upper=small[-1]
    primes=small+(23,)
    xmin=3
    denom=prod(p-1 for p in primes)
    anchors=list(subsets(primes[1:]))
    K0=5
    nb=nm=disp=on=0
    for r in map(F,('0','1/7','1/4','2/5')):
        b=betas(r,K0)
    mass={s:prod(p-2 for p in primes if p not in s)
          for s in subsets(primes)}
    assert sum(mass.values())==denom
    for anchor in anchors:
        rows=[(s,w) for s,w in mass.items()
              if all(p in s for p in anchor) and (not s or min(s)>xmin)]
        base=denom//prod(p-1 for p in anchor)//2
        assert sum(w for s,w in rows)==base
        for K in range(1,K0+1):
            mod,sim=Counter(), Counter()
            for s,w in rows:
                rec=tuple(p for p in s if p<=upper)[:K]
                mod[rec]+=w
                # A perturbed common nonnegative law, not the prime sample.
                sim[rec]+=w*((prod(s)+len(s))%3)
            assert sum(mod.values())==base
            for rec,total in mod.items():
                Z=rec[-1] if len(rec)==K else upper
                u=tuple(p for p in anchor if p<=Z)
                t=tuple(p for p in anchor if p>Z)
                assert set(u)<=set(rec)
                exp=prod(p-2 for p in small if p<=Z and p not in rec)
                exp*=prod(p-1 for p in primes if p>Z and p not in t)
                assert total==exp
                # forgetting required but unread primes must change some cells
                on+=bool(t)
                pi=prod(F(p-1,p) for p in rec)*total
                assert pi<=total
                nm+=1
            pos=sum(max(0,sim[s]-mod[s]) for s in mod)
            tv=sum(abs(sim[s]-mod[s]) for s in mod)
            assert tv==2*pos+base-sum(sim.values())
            disp+=tv
            nb+=1
    assert on
    emit('model rows/cells/unread/perturbed L1',nb,nm,on,disp)
def random_sieves():
    # Leg a carries its exclusions, b does not pay twice for shared primes.
    marks=(3,5,7,11)
    n=alter=0
    T=list(subsets(marks))
    for r in map(F,('0','1/4','2/5')):
        probs={S:r**(4-len(S))*(1-r)**len(S) for S in T}
        weight={S:sum(w for U,w in probs.items() if not set(U)&set(S)) for S in T}
        for A,B in product(T,repeat=2):
            U=set(A)|set(B)
            V=tuple(p for p in B if p not in A)
            w=weight[A]*weight[V]
            assert w==r**len(U)>=r**len(U|{3})
            alter+=weight[A]*weight[B]<w
            n+=1
        G=sum(probs[U]*prod(F(p-1,p) for p in U) for U in T)
        for A in T:
            G2=sum(probs[U]*prod(F(p-1,p) for p in U if p not in A) for U in T)
            assert G2<=G*prod(F(p,p-1) for p in A)
            assert prod(F(p,p-1)**2 for p in A)==sum(
                prod(F(p,p-1)**2-1 for p in E) for E in subsets(A))
    assert alter
    emit('random sieve pairs/strict corrections',n,alter)
X=1<<17
U=2*X+3
spf=list(range(U+1))
for d in range(2,isqrt(U)+1):
    if spf[d]!=d: continue
    for j in range(d*d,U+1,d):
        if spf[j]==j: spf[j]=d
def factor(n):
    primes=[]
    while n>1:
        p=spf[n]
        primes.append(p)
        n//=p
    return tuple(primes)
def true():
    Y=47
    r=F(1,4)
    beta=betas(r,4)
    for h in (-2,2):
        ns=exps=squareful=shared=touch=psq=0
        count=Counter()
        pref=Counter()
        sf=Counter()
        tail=0
        for n in range(X+1,2*X,2):
            if spf[n+h]!=n+h: continue
            row=factor(n)
            F0=tuple(sorted(set(row)))
            p=row[0]
            ns+=1; squareful+=len(row)>len(F0)
            A=sum((-1)**len(v) for v in subsets(F0) if prod(v)**2<n)
            AA=0
            for e in subsets(F0[1:]):
                a=prod(e)
                if a*a<n<=(a*p)**2:
                    b=n//(p*a)
                    assert a*b*p==n and a%p!=0
                    assert a>=isqrt(X)//p and a*a<=2*X
                    shared+=any(b%q==0 and q<=Y for q in e)
                    psq+=b%p==0
                    touch+=n==(a*p)**2
                    AA+=(-1)**len(e)
            assert AA==A
            s=tuple(p for p in row if p<=Y)
            count[s]+=A
            if len(F0)==len(row):
                sf[s]+=A
                for k,w in enumerate(beta,1):
                    pref[(k,s[:k])]+=A
                    exps+=1
                if len(s)>=4: tail+=abs(A)
            audit.update(repr((n,A,s)).encode())
        a1=sum(r**len(s)*abs(value) for s,value in sf.items())
        b1=sum(beta[k-1]*abs(value) for (k,s),value in pref.items() if len(s)<k)
        assert a1<=b1+r**4*(sum(abs(v) for s,v in sf.items() if len(s)<4)+tail)
        eps=sum(r**len(set(s))*abs(value) for s,value in count.items())
        emit('shift',h,ns,squareful,shared,psq,touch,exps,len(count),eps)
    # Forced repeats, even if some shifted neighbours fail primality.
    for n in (3**2,5**2,3*5**2*7,3**2*5**2,3**3*5*7,5**4):
        v=tuple(sorted(set(factor(n))))
        A=sum((-1)**len(e) for e in subsets(v) if prod(e)**2<n)
        assert A==sum((-1)**len(e) for e in subsets(v[1:])
            if prod(e)**2<n<=(v[0]*prod(e))**2)
if __name__=='__main__':
    model()
    random_sieves()
    true()
    print('sha256',audit.hexdigest())
