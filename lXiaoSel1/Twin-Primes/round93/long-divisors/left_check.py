"""LD25. Exact finite checks for algebra; no numerical asymptotic extrapolation."""
from fractions import Fraction as F
from math import gcd,lcm,prod,log
from itertools import combinations
from collections import Counter
assert __debug__
stats=Counter()
ps=[q for q in range(2,141) if all(q%d for d in range(2,q))]
def factor(n):
    out={}
    for p in ps:
        while n%p==0: n//=p;out[p]=out.get(p,0)+1
    if n>1: assert n<141**2;out[n]=1
    return out
def mu(n):
    f=factor(n)
    return 0 if any(j>=2 for j in f.values()) else (-1)**len(f)
def hp(z,j):
    return 1 if not j else (-z if j==1 else -(1-z)**2*z**(j-2))
def loc(z,j):
    return 1 if j==0 else (1-z)*z**(j-1)
def tr(z,p,M):
    return sum(F(loc(z,j),p**j) for j in range(1,M)) + F(loc(z,M),(p-1)*p**(M-1))
for z in [F(0),F(1,5),F(1,2),F(7,9),F(1)]:
    for j in range(11):
        assert loc(z,j)==sum(hp(z,i) for i in range(j+1))
        stats['layers']+=1
for p,M in [(2,9),(3,5),(5,4),(7,3)]:
    mod=p**M
    def val(n):
        return next((i for i in range(M) if n%(p**(i+1))),M)
    for h in (-2,2):
        for a,b in [(F(),F()),(F(1,2),F(1,3)),(F(2,3),F(7,8)),(F(1),F(1,3))]:
            every=F(0);prime=F(0)
            for n in range(mod):
                every+=loc(a,val(n))*loc(b,val(n+h))
                if (n+h)%p:prime+=loc(a,val(n))
            if p>2:
                assert prime/(mod-mod//p)==1-F(1,p-1)+tr(a,p,M)
                assert every/mod==1-F(2,p)+F(p-1,p)*(tr(a,p,M)+tr(b,p,M))
                assert 1-F(2,p)+F(p-1,p)*(1-b)/(p-b)==F(p-1,p)*(1-F(1,p-1)+(1-b)/(p-b))
            else:
                assert prime==mod//2
                def Q(z):
                    return z/(4*(2-z))*(1-(z/2)**(M-2))+z**(M-1)/2**M
                assert every/mod==F(1,2)+(1-a)*(1-b)*(Q(a)+Q(b))
            stats['local']+=1
for q in range(1,18):
    for e in range(1,41):
        for h in (-2,2):
            g=gcd(q,e)
            trial=lambda d: mu(d)*int((q*d+h)%e==0)
            for d in range(1,2*e+1):
                got=trial(d)
                if 2%g: assert not got; continue
                if e%2 or g==2:
                    assert got==mu(d)*int((d*(q//g)+h//g)%(e//g)==0)
                    if got:assert gcd(d,e//g)==1
                else:
                    E=e//2
                    take=not(d%2) and d//2%2 and (q*(d//2)+h//2)%E==0
                    assert got==(-mu(d//2) if take else 0)
                    if got:assert gcd(d//2,lcm(2,E))==1
                stats['mu_rows']+=1
def powerset(p):
    for j in range(len(p)+1):
        yield from combinations(p,j)
for h in (-2,2):
    for n in range(503,3076):
        if mu(n)==0:stats['repeated']+=1
        for m in (n,n+h):
            f=factor(m)
            sign=(-1)**(1+len(f))
            if mu(m):assert sign==-mu(m)
            for k in (.12,.5,.85):
                s=sum((-1)**len(p)*(log(m//prod(p))/log(m))**k for p in powerset(f))
                assert 0<sign*s<=1+1e-12
                stats['powers']+=1
# The two edge prices reconstruct one common intercept.
for a,b,c,d in [(F(2),F(3),F(5),F(1,2)),(F(1),F(1),F(1),F(0))]:
    assert d+(a-1)+(b-1)+(c-a-b+1)==d-1+c
    stats['edges']+=1
print(dict(stats))
