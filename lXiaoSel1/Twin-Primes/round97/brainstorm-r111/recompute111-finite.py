"""Independent finite sign, projection and prime-power coverage: z.7.
All cutoff decisions use exact integer powers. All R^2 and W are symbolic
quadratic polynomials in the supported f(d); f(1)=1. Python standard library.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import prod, isqrt

def rootfloor(x,a,b):
    y=x**a
    u,v=0,1<<((y.bit_length()+b-1)//b)
    while v>u+1:
        m=(v+u)//2
        if m**b<=y: u=m
        else: v=m
    assert u**b<=y<(u+1)**b
    return u
def add(target,src,c=1):
    for k,v in src.items():
        target[k]+=c*v
def allzero(d):
    return all(v==0 for v in d.values())

def test(X):
    P=bytearray(b'\1')*(2*X+3)
    P[:2]=b'\0\0'
    for p in range(2,isqrt(2*X+2)+1):
        if P[p]:
            P[p*p::p]=bytes(1+(2*X+2-p*p)//p)
    primes=[p for p in range(2,isqrt(2*X+2)+1) if P[p]]
    def fac(n):
        r=[]
        for p in primes:
            if p*p>n:break
            while n%p==0:
                r.append(p)
                n//=p
        if n>1:r.append(n)
        return tuple(r)
    a=rootfloor(X,103,500)
    b=rootfloor(X,2499,10000)
    c=rootfloor(X,2499,5000)
    w=rootfloor(X,12,25)
    if w**25==X**12:w-=1
    assert 2**10000>X and b<2*a and 24*c<X
    labels=[p for p in primes if a<p<=b]
    legal={(p,q) for p in labels for q in primes if p<q and p*q<=c}
    print('X limits',X,a,b,c,w,labels,sorted(legal))
    @lru_cache(None)
    def muvals(factors):
        return tuple((prod(s),(-1)**i) for i in range(len(factors)+1)
              for s in combinations(sorted(set(factors)),i))
    @lru_cache(None)
    def R2(factors):
        assert len(factors)==len(set(factors))
        M=Counter()
        for d,e in muvals(factors):
            if d<=w:
                for q,g in muvals(factors):
                    if q<=w:M[min(d,q),max(d,q)]+=e*g
        return M
    def cc(factors):
        m=Counter({(1,1):-2})
        for i in range(len(factors)+1):
            for subset in combinations(factors,i):
                add(m,R2(subset))
        return {k:(-1)**len(factors)*v for k,v in m.items()}
    @lru_cache(None)
    def weight(p,q):
        m=Counter()
        add(m,R2((p,)),2)
        add(m,R2((p,q)),2)
        return m
    for h in (-2,2):
        counts=Counter()
        witnesses={}
        sets=[[],[]]
        for n in range(X+1,2*X+1):
            if not P[n+h]:continue
            counts['shifted']+=1
            f=fac(n)
            assert prod(f)==n
            nuniq=len(set(f))
            sq=nuniq==len(f)
            if f[0]>a and len(f) in (3,4):
                if not sq:
                    counts['rough nonsquarefree']+=1
                else:
                    counts['V'+str(len(f))]+=1
                    m=Counter()
                    add(m,cc(f))
                    add(m,cc(f[1:]))
                    for k in range(1,len(f)+1):
                        for sub in combinations(f,k):
                            if sub[0]==f[0]:
                                add(m,R2(sub),-(-1)**len(f))
                    assert allzero(m)
            tags=[(p,q) for p,q in combinations(sorted(set(f)),2) if (p,q) in legal]
            counts['multiple']+=len(tags)>1
            for p,q in tags:
                counts['tags']+=1
                u=n//(p*q)
                uf=fac(u)
                assert u>q and u>w and u>24 and len(uf)==len(f)-2
                # Main filter is exactly 1 since X^.0001 < 2. Separate
                # nontrivial toy uses F(d)=(25-d)_+/24, integer numerator.
                toy=sum(m*max(0,25-d) for d,m in muvals(uf))
                W=weight(p,q)
                if P[u]:
                    assert toy==24 and len(tags)==1 and f==(p,q,u) and sq
                    m=Counter()
                    add(m,cc(f))
                    add(m,cc(f[1:]))
                    add(m,W)
                    assert allzero(m)
                    counts['triples']+=1
                else:
                    assert len(f)>=4 and len(uf)>=2
                    counts['composite']+=1
                    for name,flag in (
                         ('u repeated',len(set(uf))<len(uf)),
                         ('u prime power',len(set(uf))==1),
                         ('cross p or q',u%p==0 or u%q==0),
                         ('p not least',p!=f[0]),
                         ('toy negative',toy<0)):
                        if flag:
                            counts[name]+=1
                            witnesses.setdefault(name,(n,p,q,u,uf))
                    sets[0].append((n,p,W,1))
                    sets[1].append((n,p,W,toy))
        assert counts['triples']+counts['composite']==counts['tags']
        for rows in sets:
            for r in labels:
                # Multiply both sides by r*(r-2)*(r-1).
                # Direct prime Ramanujan sums vs D,A,C line formula.
                e=Counter()
                for n,p,W,coef in rows:
                    def ram(x):return r*(x%r==0)-1
                    raw=ram(-p)*((r-1)*ram(n)+ram(n+h))
                    d=int(p==r)
                    rhs=r*((r-2)*(r-1)*d+(1-d)-(r-1)*(int(n%r==0)-d))
                    add(e,W,coef*(raw-rhs))
                    assert raw==rhs
                assert allzero(e)
        print(h,dict(counts))
        print('witnesses',witnesses)
        assert all(counts[k]>0 for k in ('V3','V4','triples','composite','multiple',
                                'u repeated','cross p or q','p not least'))
        for k in ('u prime power','toy negative','rough nonsquarefree'):
            if not counts[k]:print('missing branch',k)

if __name__=='__main__':
    for X in (100003,237011):test(X)
