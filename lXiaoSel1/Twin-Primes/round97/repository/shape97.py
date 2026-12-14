"""R97r-S finite checks only. Standard library, no floating decisions."""
from collections import Counter
from fractions import Fraction as F
from math import prod,isqrt,gcd,comb
from itertools import combinations,product


def groups(a,r):
    # unordered set partitions of the actual objects; products then sorted
    if not a:
        if r==0: yield ()
        return
    if r<1 or r>len(a): return
    for mask in range(1<<(len(a)-1)):
        u=[a[0]]
        v=[]
        for j,x in enumerate(a[1:]):
            (u if mask>>j&1 else v).append(x)
        for rest in groups(v,r-1):
            yield tuple(sorted((prod(u),*rest)))


def pilot(a):
    # bisection into dyads is one log grid; coarser grid has collisions
    pair=list(groups(a,2));tri=list(groups(a,3))
    for s in (1,2):
        lab=lambda b:tuple((x.bit_length()-1)//s for x in b)
        u=Counter(map(lab,pair)); v=Counter(map(lab,tri))
        for b in tri:
            for tt in groups(b,2): u[lab(tt)]-=1
        j=len(a)
        if j==2:
            assert u==Counter([lab(a)]) and not v
        if j==3:
            assert u==Counter() and v==Counter([lab(a)])
        assert sum(v.values())==[0,0,0,1,6,25,90][j]
        assert sum(u.values())==[0,0,1,-0,-11,-60,-239][j]
        assert sum(map(abs,u.values()))+sum(v.values())<=391
    return len(pair),len(tri)


def finite():
    X=1<<17
    y=6
    assert y**200<X**33<(y+1)**200
    z=2*X+3
    sp=list(range(z))
    for t in range(2,isqrt(z)+1):
        if sp[t]==t:
            for l in range(t*t,z,t):
                if sp[l]==l:sp[l]=t
    def factors(n):
        while n>1:
            p=sp[n]
            yield p
            n//=p
    both=[]
    for h in (-2,2):
        totals=Counter()
        for n in range(X+1,2*X+1,2):
            m=n+h
            a=tuple(factors(m))
            if a[0]<=y or len(a)!=len(set(a)):continue
            totals[len(a)]+=1
            if len(a)<=3:pilot(a)
            if len(a)>=2:
                p=a[0]
                val2=4-2**(len(a)-1)
                if len(a)==2:
                    assert val2==2
                if len(a)==3:
                    assert not val2
                if len(a)>=4:
                    assert val2<0
        both.append(tuple(totals[r] for r in range(1,7)))
    print('X, true -/+ rank rows:',X,*both)
    a=(7,11,13,17,19,23,29,31)
    tot=[0,0,0]
    for j in range(1,7):
        for b in combinations(a,j):
            p,q=pilot(b);tot[0]+=1;tot[1]+=p;tot[2]+=q
    print('symbolic supports / two- and three-block decompositions:',*tot)


def checks():
    # one and two full blocks may be removed from either interval
    tests=0
    for q in range(3,54,2):
        units=[a for a in range(q) if gcd(a,q)==1]
        for a in units:
            for M,N in ((q+1,2*q-1),(2*q+3,3*q+2),(q-1,1)):
                def cent(r,s):
                    products=Counter((x*y)%q for x in range(a,a+r)
                                     for y in range(a,a+s))
                    return products[a]*len(units)-sum(products[u] for u in units)
                assert cent(M,N)==cent(M%q,N%q)
                tests+=1
    print('unit-class constant-term checks:',tests)


if __name__=='__main__':
    finite()
    checks()
