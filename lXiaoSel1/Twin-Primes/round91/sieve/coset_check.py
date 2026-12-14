"""R91s.2. Exact unit tests for moments and the nonunit change of axis.
These are algebra checks, not verification of asymptotic bounds. Run py -3 -B.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd
from six_axes_check import root, prime


def test(p,complete):
    m=p-1
    G=range(1,p)
    R=range(m)
    z0=root(p,m)
    ex={pow(z0,i,p):i for i in R}
    inv=[0]+[pow(i,-1,p) for i in G]
    q=m*p+1
    while not prime(q): q+=m*p
    t=root(q,m)
    def ch(k,y): return pow(t,k*ex[y%p]%m,q) if y%p else 0
    leg=[0]+[1-2*(ex[y]%2) for y in G]
    counts=Counter()
    for h in G:
        if m%h:continue
        n=m//h
        H=[x for x in G if ex[x]%n==0]
        HH=set(H)
        K=range(h,m,h)
        M=[[x for x in G if ex[x]%n==z] for z in range(n)]
        assert len(H)==h and all(len(X)==h for X in M)
        # The expanded expression in (5); no missing d=0 contribution.
        corr=Counter()
        W=Counter()
        for x,a,c in product(H,repeat=3):
            d=x*a*inv[c]%p
            total=0
            for z in G:
                r=(x*z-1)*(a*z-1)%p
                s=(z-1)*(c*z-1)%p
                if r*s:
                    total+=n*(r*inv[s]%p in HH)-1
            corr[d]+=total
        for a,c,l in product(H,repeat=3):
            if a==1 or l==1:continue
            b=((a-l*(1+c))**2+4*l*(1-l)*c)%p
            u=((2*l-1)*a-l*(1+c))%p
            g=(1-l)*(a-1)
            assert (b-u*u-4*g*(g+1+u))%p==0
            W[u,b]+=1
            counts['fibres']+=1
        energy=sum(x*x for x in Counter((a-1)*(b-1)%p for a in H for b in H).values())
        assert sum(x*x for x in W.values())<=2*h*energy
        for tau in R:
            lhs=sum((sum(ch(d,x-1)*ch(tau,x) for x in U)*
                     sum(ch(-d,x-1)*ch(-tau,x) for x in U))**2 for d in K for U in M)
            rhs=sum(c*ch(tau,x) for x,c in corr.items())
            assert (lhs-rhs)%q==0
            counts['moments']+=1

    # Check all monic pairs (u,b) correspond to ordered roots over F_p, F_p².
    # Realise the extension with Z²=z0. Its quadratic character is the
    # Legendre symbol of Norm(a+bZ)=a²-z0 b².
    pair=Counter()
    i2=inv[2]
    for u,b in product(range(p),repeat=2):
        pair[-(u+b)*i2%p,u*b%p]+=1
        pair[-u%p,(u*u-z0*b*b)%p]+=1
    assert len(pair)==p*p and set(pair.values())=={2}
    for d in (4,6):
        base=G if complete else range(1,5)
        for word in combinations_with_replacement(base,d):
            def prod_sym(y):
                r=1
                for x in word:r=r*y(x)%p
                return leg[r]
            raw=sum(prod_sym(lambda x:x*x+2*u*x+b) for u,b in pair)
            rat=sum(prod_sym(lambda x:x-z) for z in range(p))
            ext=sum(prod_sym(lambda x:(x-u)**2-z0*b*b) for u,b in product(range(p),repeat=2))
            assert 2*raw==rat*rat+ext
            if any(e%2==1 for e in Counter(word).values()):
                assert rat*rat<=(d-1)**2*p and abs(ext)<=(d-1)*p
            counts['words']+=1

    # Nonunit lifts: test the complete multiset of triples (i,Ai+Bj,i-j).
    slopes=product(R,repeat=2) if complete else product([0,1,2,3,4,7],repeat=2)
    for A,B in slopes:
        b0=gcd(B,m)
        pairs=Counter((i,(A*i+B*j)%m,(i-j)%m) for i,j in product(R,repeat=2))
        new=Counter(((r+B*z)%m,((A+B)*r+B*s)%m,((A+B)*z-s)%m)
                    for r,z,s in product(range(b0),R,R))
        assert len(new)==len(pairs) and all(new[v]==c*b0 for v,c in pairs.items())
        counts['lifts']+=1
    print('p,q,tests:',p,q,dict(counts))


def exponents():
    # j=2: Q exponent max for h>=p^1/2 and for alpha in [1/2,11/21].
    for r in range(1,701):
        eta=F(1,3)+F(r,2100)
        alpha=1-eta
        loss=max(F(0),2*eta-1)
        Q2=max(-eta,1-3*eta,F(1,2)-F(5,4)*eta+loss/4,(1-3*eta+loss)/4)
        Q3=max(-eta,1-3*eta,F(1,3)-eta+loss/6,(1-3*eta+loss)/6)
        if eta>=F(1,2):
            assert Q2<=-F(1,8) and Q3<=-F(1,12)
        else:
            assert Q3<=(F(1,3)-eta)/2
        if F(1,2)<alpha<=F(11,21):
            assert alpha/2-F(1,4)+Q2/8==(21*alpha-11)/32
        if alpha<=F(5,9):
            eps=min(F(1,36),F(5,9)-alpha)
            assert alpha+Q3<=F(1,2)-3*eps/2
    print('700 exponent points')


if __name__=='__main__':
    assert __debug__
    for p in [3,5,7,11,13,17,19,23,29]:
        test(p,p<=11)
    exponents()
