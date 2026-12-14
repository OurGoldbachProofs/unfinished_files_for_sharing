"""Arithmetic unit tests for R97x. No floating point tests and no analytic inputs.

The first part uses log-exponent grids (labels can have equal values; they
remain distinct); the second uses the integers themselves.  In the latter
the two rational-power comparisons choose one cut per small record, not per n.
Run: py -3 -B reflect97.py
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement
from math import comb, prod, isqrt

# 1-CDF of beta(4,5) on -1<t<1, constant off the interval, C^3.
# Its non-symmetry permits a check of the mirror step F*.
def coeff(r):
    return tuple((-280)*(-1)**i*comb(4,i)*prod(range(5+i-r,5+i))
                 for i in range(5))
def deriv(u,r):
    return (int(r==0) + sum(F(v,4+i)*u**(4+i-r)
                             for i,v in enumerate(coeff(r)))) / 2**r
def bound(r):
    return sum(abs(F(v,(4+i)*2**r)) for i,v in enumerate(coeff(r)))
for r in range(4):
    assert (deriv(F(0),r),deriv(F(1),r))==(int(r==0),0)
@lru_cache(None)
def f(z):
    if z<=-1: return 1
    if z>=1: return 0
    v=deriv(F(1+z,2),0)
    assert 0<=v<=1
    return v
def fd(z):
    return 1-f(-z)
assert fd(F(0))!=f(F(0))

# Each product indexed by a labelled subset occurs separately.
def table(xs):
    c=[(0,1)]
    for v in xs: c += [(u+v,-mu) for u,mu in c]
    return c
def smooth(t,a,width,kernel=f):
    return sum(mu*kernel(F(v-a,width)) for v,mu in t)
def sharp(t,a,closed=False):
    return sum(mu for v,mu in t if v<a or (v==a and closed))
def partitions():
    nreflect=nsharp=nsplit=nfd=0
    for k in range(1,7):
        for xs in combinations_with_replacement(range(1,6),k):
            z=sum(xs)
            t=table(xs)
            lmb=(-1)**k
            a=z//2
            for w in [2,4]:
                assert lmb*smooth(t,a,w)==-smooth(t,z-a,w,fd)
                nreflect+=1
                small=tuple(x for x in xs if x<=w)
                large=tuple(x for x in xs if x>w)
                s,b=table(small),table(large)
                value=0
                for v,mu in b:
                    h=smooth(s,a-v,w)
                    value+=mu*h
                    if small:
                        m=min(3,len(small))
                        assert abs(h) <= 2**(len(small)-m)*bound(m)*prod(
                            F(x,w) for x in small[:m])
                        if v<=a-w-sum(small) or v>=a+w: assert h==0
                        nfd+=1
                assert value==smooth(t,a,w)
                nsplit+=1
            for a in set((z//2,z//2+1,xs[0],0,z)):
                assert lmb*sharp(t,a)==-sharp(t,z-a,True)
                nsharp+=1
    print('mirror smooth/sharp, split, derivative:',nreflect,nsharp,nsplit,nfd)

# Integer part: for each record s choose a unique divisor u in a toy
# exponent window (largest eligible), then a pair of rational cuts enclosing
# log_{2X}u, log_X u, rounded *outwards* with denominator Q. The comparisons
# d^Q < n^r are exact. The band always contains u itself.
X=1<<16
Q=192
Y=23
def sieve():
    sp=list(range(2*X+3))
    for p in range(2,isqrt(2*X+2)+1):
        if sp[p]==p:
            for r in range(p*p,2*X+3,p):
                if sp[r]==r: sp[r]=p
    return sp
sp=sieve()
def factors(n):
    ans=[]
    while n>1:
        p=sp[n]
        ans.append(p)
        n//=p
    return ans
def mobdiv(ps):
    t=[(1,1)]
    for p in sorted(set(ps)):
        t += [(u*p,-mu) for u,mu in t]
    return sorted(t)
@lru_cache(None)
def choose(s):
    pool=[(u,v) for u,v in mobdiv(factors(s)) if 80<=u<=188]
    if not pool: return None
    u,v=max(pool)
    z=u**Q
    a=(z.bit_length()-1)//17
    b=(z.bit_length()-1)//16+1
    assert (2*X)**a<z<X**b and 0<a<b<Q//2
    return u,v,a,b
def sample(h):
    digest=sha256()
    hits=repeats=split=anchors=other=gap=0
    summary=defaultdict(lambda: [0]*7)
    for n in range(X+1,2*X+1,2):
        if sp[n+h]!=n+h: continue
        hits+=1
        ps=factors(n)
        small=[p for p in ps if p<=Y]
        rest=[p for p in ps if p>Y]
        s=prod(small)
        d=mobdiv(ps)
        assert d==sorted((x*y,u*v) for x,u in mobdiv(small)
                         for y,v in mobdiv(rest))
        split+=len(d)
        if len(ps)!=len(set(ps)):
            repeats+=1
            continue
        args=choose(s)
        if args is None: continue
        u,v,a,b=args
        anchors+=1
        lmb=(-1)**len(ps)
        t=[(x**Q,m) for x,m in d]
        obs=[sharp(t,n**r) for r in (a,b)]
        rev=[lmb*sharp(t,n**(Q-r)) for r in (a,b)]
        assert obs==[-v1 for v1 in rev]
        collided=[(x,m) for x,m in d if x!=u and n**a<=x**Q<n**b]
        assert all(u<=2*x and x<=2*u for x,_ in collided)
        assert obs[1]-obs[0]==v+sum(mu for _,mu in collided)
        if not collided: gap+=1
        else: other+=len(collided)
        row=summary[s]
        for i,val in enumerate(obs+rev+[v,len(collided),1]):
            row[i]+=val
        digest.update(str((n,s,u,a,b,obs,collided)).encode('ascii'))
    tv=tv1=0
    for s,(l,r,L,R,sg,err,hits_s) in sorted(summary.items()):
        assert (l,r)==(-L,-R) and abs(r-l-sg)<=err
        assert abs(sg)==hits_s and 2*max(abs(l),abs(r))>=hits_s-err
        tv+=max(abs(l),abs(r))
        tv1+=max(abs(L),abs(R))
    assert tv==tv1 and 2*tv>=anchors-other and other and gap
    print('h, rows, repeats, split terms, records, targets, isolated, neighbours, TV:',
          h,hits,repeats,split,len(summary),anchors,gap,other,tv)
    print(digest.hexdigest())
if __name__=='__main__':
    partitions()
    sample(-2)
    sample(2)
