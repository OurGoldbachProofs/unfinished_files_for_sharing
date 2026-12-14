"""LD4 exact finite identities, no test of distributional convergence."""
from itertools import combinations_with_replacement, product
from fractions import Fraction
from math import gcd, isqrt, prod
from collections import Counter

def allpack():
    # Integral tick ceilings; capacities in third ticks detect the sharp obstruction.
    count=0
    for k in range(1,5):
        for b0 in combinations_with_replacement(range(1,5), k):
            b=b0[::-1]
            cost=max(sum(b[:i])+3*b[i] for i in range(k))
            loads={tuple(sorted(sum(3*x for x,y in zip(b,a) if y==j)
                         for j in range(3))) for a in product(range(3),repeat=k)}
            for q in (cost-1,cost):
                fits=all(any(all(x<=y for x,y in zip(ls,(a,c,3*q-a-c))) for ls in loads)
                         for a in range(3*q//3+1) for c in range(a,(3*q-a)//2+1))
                assert fits==(q>=cost),(b,q)
                count+=1
    return count

def ranktest():
    # Order of rational products, with many exact equalities, no floating logs.
    vals=[(a,b,c,Fraction(a*b,c)) for a,b,c in product(range(1,10),repeat=3)]
    tests=sorted(set(row[-1] for row in vals))
    # Small exact analogue: testing a*b/c <= T by ranks of sorted products.
    for T in tests:
        rank={x:i for i,x in enumerate(sorted({Fraction(a*b) for a,b,c,v in vals}
                |{c*T for a,b,c,v in vals}))}
        M=2*len(rank)
        for a,b,c,v in vals:
            diff=(rank[c*T]-rank[a*b])%M
            assert (v<=T)==(diff<M//2) and (v==T)==(diff==0)
    return len(tests)*len(vals)

def mu(n):
    r=1
    for p in range(2,n+1):
        if not n%p:
            r=-r
            n//=p
            if not n%p:return 0
    return r

def primes(N):
    s=bytearray(b'\1')*(N+1)
    s[0]=s[1]=0
    for p in range(2,isqrt(N)+1):
        if s[p]:s[p*p::p]=bytes((N-p*p)//p+1)
    return s

def two():
    # X=2^22. p<=17 < X^.19; t_i <=5 < X^.107; all satisfy q=.624.
    X=2**22
    ps=primes(2*X+2)
    assert 3*190<=624 and 190+107+3*107<=624
    assert 17**100<X**19 and 5**1000<X**107
    for cop in (True,False):
        c=Counter()
        for p,a,b in product((13,17),(1,3,5),(1,3,5)):
            if cop and gcd(a,b)!=1:continue
            c[p*a*b]-=mu(a)*mu(b)
        if cop:
            for d,v in c.items():
                p=13 if d%13==0 else 17
                t=d//p
                assert v==mu(d)*sum(t%a==0 and t//a<=5 for a in range(1,6))
            assert (c[13],c[13*3],c[13*3*5])==(-1,2,-2)
        for h in (2,-2):
            # Exact coefficient of each formal log m, not float equality.
            L=Counter(); R=Counter()
            for p,a,b in product((13,17),(1,3,5),(1,3,5)):
                if cop and gcd(a,b)!=1:continue
                d=p*a*b
                for m in range(X//d+1,(2*X)//d+1):
                    if ps[m*d+h]:L[m]-=mu(a)*mu(b)
            for n in range(X+1,2*X+1,2):
                if ps[n+h]:
                    for d,v in c.items():
                        if n%d==0:R[n//d]+=v
            assert L==R
            print("coprime",cop,"h",h,"signed #",sum(L.values()),"formal variation",sum(map(abs,L.values())))

def endpoint():
    # Exact algebra of the first derivative for G=1, 1+2z and (1-t-z)^-1.
    s,t=Fraction(53,100),Fraction(19,100)
    def apply(g0,g1):return g0-(1-s)*g1
    assert apply(1,0)==1 and apply(1,2)==2*s-1
    assert apply(1/(1-t),1/(1-t)**2)==(s-t)/(1-t)**2
    for p in (13,17):
        V=Fraction(1,3)
        for a in (1,3,5,9,15,25):
            d=p*a
            assert -mu(d)+V*mu(d//p)==-mu(d)*(1+V)
    print("slope tests",apply(1,2),apply(1/(1-t),1/(1-t)**2))

if __name__=='__main__':
    print("3-bin tests",allpack(),"rational comparisons",ranktest())
    endpoint()
    two()
