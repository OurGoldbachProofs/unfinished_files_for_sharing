"""R92d. Rational compound-Poisson moment certificate and finite multiplicity test."""
from fractions import Fraction as F
from math import factorial,comb,log,isqrt
from collections import Counter
from itertools import product
A,B=F(11,25),F(27,20)
m=[F(1)]
coeff=[F(1)]
P=[F(1)]+[F(0)]*5
for j in range(1,7):
    m.append(sum(comb(j-1,i-1)*m[j-i]*(B**i-A**i)/i for i in range(1,j+1)))
    if j>=2:
        coeff=[a-b*(j-1)**2 for a,b in zip(coeff+[0],[0]+coeff)]
    term=F((-4)**j,factorial(2*j))*m[j]
    if j<=5:
        for i,t in enumerate(coeff):P[i]+=t*term
    else: assert 0<term<F(104,100000)
print('P5', *[str(x) for x in P[:5]])
for d in (3,4,5):
    y=sum(v*F(1,d*d)**i for i,v in enumerate(P))
    assert y<-F(6,1000)
    print('degree',d,'exact',y)
# Drop all negative powers of t from the derivative except the constant.
deriv=P[1]+sum(i*max(P[i],0)*F(1,36)**(i-1) for i in range(2,len(P)))
assert deriv < -F(5,100)
assert P[0]<-F(32,10000) and P[0]+term<-F(2,1000)
print('derivative upper',float(deriv),'large D upper',float(P[0]+term),
      'A/B^2',A/B**2)
# Literal distinct factors in (A/D², B/D²], multiplicity in the polynomial, not in p|n.
D=3
K=2**16
spf=list(range(2*K+1))
for p in range(2,isqrt(2*K)+1):
    if spf[p]==p:
        for n in range(p*p,2*K+1,p):
            if spf[n]==n:spf[n]=p
tot=Counter()
for n in range(K+1,2*K+1):
    temp=n;exps=Counter()
    while temp!=1:exps[spf[temp]]+=1;temp//=spf[temp]
    tags=[p for p in exps if n**A.numerator<p**(D*D*A.denominator)
                  and p**(D*D*B.denominator)<=n**B.numerator]
    U=D*D*sum(log(p)/log(n) for p in tags)
    assert 0<=U<=D*D+1e-10
    if spf[n]==n:assert U==0;tot['primes']+=1
    if any(exps[p]>1 for p in tags):tot['power_in_band']+=1
    if tags:tot['has_tag']+=1
    for j in range(1,D+1):
        # Distinct set, not powers, governs divisibility for every monomial term.
        s=0.
        for a in product(tags,repeat=j):
            wt=1.;q=1
            for p in a:wt*=D*D*log(p)/log(n)
            for p in set(a):q*=p
            assert n%q==0
            s+=wt
            if len(set(a))<len(a):tot['repeat_terms']+=1
        assert abs(s-U**j)<1e-10
print(K,dict(tot))
