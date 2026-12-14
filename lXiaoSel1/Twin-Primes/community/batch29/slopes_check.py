"""Exact finite checks for two-slopes.md. These test identities, not a limiting theorem."""
from collections import Counter
from math import gcd,isqrt
from random import Random
from fractions import Fraction as Q
from itertools import product

def prime(q):
    return q>1 and all(q%d for d in range(2,isqrt(q)+1))

def row(p):
    m=p-1
    I=range(m)
    field=p*m+1
    while not prime(field):
        field+=p*m
    def root(q,n):
        for i in range(2,q):
            t=pow(i,(q-1)//n,q)
            if len({pow(t,j,q) for j in range(n)})==n: return t
        assert False
    base=root(p,m); W=root(field,m); Z=root(field,p)
    V=[pow(base,t,p) for t in I]
    def gauss(sign):
        return [sum(pow(W,(sign*t*x)%m,field)*pow(Z,(sign*V[t])%p,field)
                    for t in I)%field for x in I]
    g=gauss(1); gb=gauss(-1)
    assert all(g[x]*gb[x]%field==(1 if x==0 else p) for x in I)
    rand=Random(110+p)
    cases=0
    def labels():
        return {x for x in I if rand.randrange(3)}
    r=isqrt(p)
    forced=set(range(r))
    tests=[(1,1,1,1,labels(),labels()),(1,1,1+m//2,1,forced,forced),
             (1,1,2,-3,labels(),labels()),(2,2,2,4,labels(),labels())]
    tests+=[tuple(rand.randrange(m) for _ in range(4))+(labels(),labels()) for _ in range(4)]
    def transform(S):
        # Unnormalized. In the x,j expansion the constant is 1/m.
        return [sum(pow(W,(-s*k)%m,field) for s in S)%field for k in I]
    count=0
    for n,(A,B,C,E,S,T) in enumerate(tests):
        assert 0<=len(S)<=m and 0<=len(T)<=m
        def mask(i,j):
            return (A*i+B*j)%m in S and (C*i+E*j)%m in T
        if n==1:
            assert sum(mask(i,j) for i in I for j in I)==m*r//2
        def gram(i,k):
            return sum(gb[(i-j)%m]*g[(k-j)%m] for j in I if mask(i,j) and mask(k,j))%field
        direct=sum(gram(i,k)*gram(k,i) for i in I for k in I)%field
        pairs=[(u,v) for u in I for v in I if ((A+B)*u+(C+E)*v)%m==0]
        assert max(Counter(u for u,v in pairs).values())==gcd(C+E,m)
        assert max(Counter(v for u,v in pairs).values())==gcd(A+B,m)
        def four(a,b,S,d,e):
            return {s for s in S if (s+a*d)%m in S and (s+b*e)%m in S
                    and (s+a*d+b*e)%m in S}
        acc=cnt1=cnt2=0
        for d,e in product(I,repeat=2):
            F=four(A,B,S,d,e); H=four(C,E,T,d,e)
            cnt1+=len(F);cnt2+=len(H)
            ker=[(gb[x]*gb[(x+d-e)%m]*g[(x+d)%m]*g[(x-e)%m])%field for x in I]
            val=sum(ker[x] for x,j in product(I,repeat=2)
                    if (A*x+(A+B)*j)%m in F and (C*x+(C+E)*j)%m in H)%field
            acc+=val
            f=transform(F);h=transform(H)
            result=sum(f[u]*h[v]*sum(ker[x]*pow(W,(x*(A*u+C*v))%m,field)
                            for x in I) for u,v in pairs)%field
            assert result==m*val%field
            count+=1
        assert cnt1<=gcd(A,m)*gcd(B,m)*len(S)**3
        assert cnt2<=gcd(C,m)*gcd(E,m)*len(T)**3
        assert acc%field==direct
        cases+=1
    return p,field,cases,count

def prices():
    for k,t,u in product(range(13),range(1,13),range(1,13)):
        val=Q(k*(t+u-1)-k*(k-1),t*u)
        assert val==Q(k*(u+t-k),t*u)
        assert (int(k>0)-val)**2==int(k>0)*Q((k-t)**2*(k-u)**2,t*t*u*u)
    small=Q(7,2)-Q(18,4)
    assert small==-1
    assert 18<Q(37,2) and 18+3<23
    assert 3+Q(37,2)+1<23<24
    assert 24-(3+Q(37,2))-2==Q(1,2)
    return 13*12**2

if __name__=='__main__':
    assert __debug__
    print('prime/field/tests/rectangles', [row(p) for p in (5,7,11,13,17)])
    print('prices',prices())
