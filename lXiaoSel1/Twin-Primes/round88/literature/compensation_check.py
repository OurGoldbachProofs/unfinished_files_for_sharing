"""Own arithmetic checks, no external dependencies, no probabilistic claims."""
from math import isqrt, log, prod, exp
from fractions import Fraction as F
X = 1 << 18
Y, Z, w = 125, 5, 3
N = 2*X + 18
lpf = list(range(N+1))
for p in range(2,isqrt(N)+1):
    if lpf[p]==p:
        for k in range(p*p,N+1,p):
            if lpf[k]==k: lpf[k]=p
prime = lambda m: m>=2 and lpf[m]==m
lam = [1]*(N+1); mu = [1]*(N+1)
for k in range(2,N+1):
    p=lpf[k]; m=k//p
    lam[k]=-lam[m]
    mu[k]=-mu[m] if m%p else 0
band=[p for p in range(Z+1,Y+1) if prime(p)]
def V(y): return prod(F(p-1,p) for p in range(2,y+1) if prime(p))
alpha=V(Y)/(V(Z)-V(Y))
assert 0<alpha<1 and (1+alpha)*V(Y)==alpha*V(Z)
a,b=alpha.numerator,alpha.denominator
S=1.320323631693739
L=log(X)
print("X,Y,Z,w,alpha",X,Y,Z,w,float(alpha),"fixed-limit-constant",1.5*exp(-0.5772156649015329)*log(3))
def wrow(k): return 3 if k%6 in (1,5) else 0
def rt(n): return b if lpf[n]>Y else (-a if lpf[n]>Z else 0)
def fw(n,k): return wrow(k)*(b+lam[n]*rt(n))
for h in [2,-2]:
    def f(n): return fw(n,n+h)
    I=range(X+1,2*X+1)
    obs=[sum(log(n+h) for n in I if n%d==0 and prime(n+h))/X for d in [1,2,3]]
    print("h",h,"true shifted log-weight /X, d=1,2,3",[round(v,8) for v in obs])
    assert not any(f(n) for n in I if prime(n))
    assert all(f(n)==b*wrow(n+h) for d in range(2,Z+1) for n in range((X//d+1)*d,2*X+1,d))
    assert all(f(n)==fw(n+h+(2 if (n+h)%6==5 else -2),n+h) for n in I if n%3 and wrow(n+h))
    print("true twin hits",sum(prime(n) and prime(n+h) for n in I),"model",0)
    for name,sign in [('mu',mu),('lambda',lam)]:
        signed=0; inverse=0; absmodel=0; absgenuine=0
        for p in band:
            rows=range((X//p+1)*p,2*X+1,p)
            val=sum(sign[n]*(f(n)-b*wrow(n+h)) for n in rows)
            expected=-a*sum(wrow(n+h)*(sign[n]!=0) for n in rows if lpf[n]>Z)
            assert val==expected<0
            signed+=val
            inverse+=expected
            absmodel+=abs(sum(sign[n]*f(n) for n in rows))
            absgenuine+=abs(sum(sign[n]*log(n+h) for n in rows if prime(n+h)))
        norm=S*X/L
        print(name,len(band),"band correction, |model|, |true| /HL",*(round(v,7) for v in (signed/b/norm,absmodel/b/norm,absgenuine/norm)))
        assert signed==inverse
# Pair exclusivity for either oriented restricted or common table.
for j in range((X-6)//6,(2*X+8)//6+1):
    l,r=6*j-1,6*j+1
    for t,v in [(fw(l,r),fw(r,l))]+[(fw(r-h,r),fw(l-h,l)) for h in [2,-2]]:
        assert t/b/log(r)+v/b/log(l) <= 1
print("integer identities passed")
