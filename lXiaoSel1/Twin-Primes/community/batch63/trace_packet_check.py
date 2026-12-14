"""Exact finite checks for B63's Bonferroni, CRT, local packet and unit peeling."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm, prod


def budget():
    lo, hi, r0 = map(F, ('.593','.593003','.0159'))
    r1, ell = F('.015901'), F('.003101')
    Q, N = hi+3*ell, 1-r1
    assert Q==F('.602306')
    assert F('.458002')+3*ell==F('.467305')<N/2
    assert 2*(Q-F('.135'))==F('.934612')<N
    assert lo+r0==F('.6089')>Q
    assert 2*Q-N+F('.01')==F('.230513')
    assert 4*F(5,6)+1==F(13,3)
    assert lo+F(1,2)-(1-r0)==F('.1089')
    assert Q+F(1,2)-N==F('.118207')
    assert 2*lo-1==F('.186')
    for m in range(181):
        est = sum((-1)**j*comb(m,j) for j in range(4))
        rem = (m==0)-est
        assert rem == (comb(m-1,3) if m else 0)
        assert 0<=rem<=comb(m,4)
    print("exponents, tail and gaps:", Q, N, F(13,3), F('.1089'), F('.118207'), "181")


def local():
    tests=deg=0
    # Equality of local sums checked in Q[zeta_l], with sum of all l powers 0.
    for ell in (5,7,11):
        for x1,x2,b in product(range(ell),repeat=3):
            lhs=[0]*ell
            for eta in range(1,ell):
                eta2=(eta-b)%ell
                if eta2:
                    lhs[(-eta*x1+eta2*x2)%ell]+=1
            rhs=[0]*ell
            k1,k2=(-b*x1)%ell,(-b*x2)%ell
            rhs[k2]+=ell*(x1==x2)-1+(b==0)
            rhs[k1]-=1
            assert len(set(a-b for a,b in zip(lhs,rhs)))==1
            tests+=1
            deg+=x1==x2
    print("local packets and coincident roots:", tests,deg)


def crt(a,b,m,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n)


def xroot(r,d,s0):
    return (2*pow(r,-1,d)-s0)*pow(6,-1,d)%d


def glue():
    tests=pair_tests=units=0
    for q1,q2,r,r2 in ((35,77,13,19),(35,77,13,97),(35,143,19,31),
                        (5*7*11,7*11*17,13,19)):
        Q, com=lcm(q1,q2),gcd(q1,q2)
        assert r%6==r2%6==1
        s0=1
        # Whole packet frequency and local coordinates (sample to bound cost).
        for h1,h2 in product(range(1,min(q1,40)),range(1,min(q2,40))):
            if gcd(h1,q1)!=1 or gcd(h2,q2)!=1:
                continue
            n=(h1*(q2//com)-h2*(q1//com))%Q
            for ell in (5,7,11,13,17,19):
                if Q%ell:
                    continue
                eta1=h1*pow(q1//ell,-1,ell) if q1%ell==0 else 0
                eta2=h2*pow(q2//ell,-1,ell) if q2%ell==0 else 0
                assert (eta1-eta2-n*pow(Q//ell,-1,ell))%ell==0
                pair_tests+=1
        commons=[ell for ell in (5,7,11,13,17,19) if com%ell==0]
        for b in product((False,True),repeat=len(commons)):
            right=prod(ell for ell,who in zip(commons,b) if who)
            left=com//right
            D1,D2=q1//right,q2//left
            assert gcd(D1,D2)==1 and D1*D2==Q
            z=crt(xroot(r,D1,s0),xroot(r2,D2,s0),D1,D2)
            A=-2*(r2-r)*pow(6*r*r2,-1,D1)
            B=(2-r2*s0)*pow(D1,-1,6*r2)
            C=(6*r2)*A+D1*B
            G=6*r2*D1
            inv=pow(D2,-1,G)
            for n in range(-53,54):
                assert (F(-n*z,Q)-F(n*C*inv,G)
                        -F(n,Q)*(s0-F(2,r2))/6).denominator==1
                for d in range(1,min(D2,53)+1):
                    if D2%d==n%d==0:
                        c0=n*inv
                        c1=n//d*pow(D2//d,-1,G)
                        assert (c0-c1)%G==0
                        units+=1
                tests+=1
    print("CRT packet coordinates, reciprocity, exact unit peeling:",pair_tests,tests,units)


if __name__=="__main__":
    budget()
    local()
    glue()
