"""R97-L35. Exact polynomial, conditional law, lattice and circle checks."""
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
from math import comb,prod,isqrt,log,sqrt

pr=(3,5,7,11)
@lru_cache(None)
def fac(n):
    k=2; f=Counter()
    while k*k<=n:
        while n%k==0:n//=k; f[k]+=1
        k+=1 if k==2 else 2
    if n>1:f[n]+=1
    return f

def phi(n):return prod((p-1)*p**(k-1) for p,k in fac(n).items())
def small(n):return prod(p**i for p,i in fac(n).items() if p in pr)
def divisors(n):return [prod(x) for x in product(*[[p**i for i in range(k+1)] for p,k in fac(n).items()])]
def model(b):return prod(F(1,p**fac(b)[p]) if b%p==0 else F(p-2,p-1) for p in pr)

@lru_cache(None)
def poly(b,N):
    w=[F(phi(b),phi(b*p)) for p in pr]
    g=[F(1)]*(N+1)
    for w0 in w:
        for i in range(1,N+1):g[i]+=w0*g[i-1]
    G=prod(1/(1-w0) for w0 in w)
    assert F(1,phi(b))/G==model(b)
    def P(v):return sum((-1)**i*comb(v,i)*g[N-i] for i in range(min(N,v)+1))/g[N]
    def coeff(j):return sum((-1)**(i+j)*comb(j,i)*P(i)**2 for i in range(j+1))
    a=[coeff(j) for j in range(2*N+1)]
    # Ordered binomial supports, shared coordinates appear twice in degrees.
    for j in range(2*N+1):
        c=F(0)
        for r in range(j+1):
            for s in range(j-r+1):
                u=j-r-s
                if r+u>N or s+u>N:continue
                c+=(-1)**(r+s)*comb(j,r)*comb(j-r,s)*g[N-r-u]*g[N-s-u]
        assert c/g[N]**2==a[j]
    mean=F(0)
    for bit in product((0,1),repeat=len(pr)):
        v=sum(bit)
        mass=prod(t if z else 1-t for z,t in zip(bit,w))
        assert sum(c*comb(v,j) for j,c in enumerate(a))==P(v)**2>=int(v==0)
        mean+=mass*P(v)**2
    assert F(1)/G<=mean<=G/g[N]**2
    return a
pairs=0
for b in (1,3,5,9,15,35,81,45,1155,3**4*7**2):
    for N in range(1,7):
        poly(b,N);pairs+=1
print("polynomials, conditional values",pairs,16*pairs)

X=2**15
prime=bytearray([1])*(2*X+3)
prime[:2]=bytes(2)
for p in range(2,isqrt(2*X+2)+1):
    if prime[p]:prime[p*p::p]=bytes((2*X+2-p*p)//p+1)
for h in (-2,2):
    c=Counter();N=2
    for n in range(X+1,2*X+1):
        if not prime[n+h]:continue
        c["prime rows"]+=1
        z=small(n)
        for d in divisors(n//z):
            if d<=1 or d>3*isqrt(X):continue
            c["divisors"]+=1
            if X<d*d<=4*X and prime[d]:
                c["root primes"]+=1
                if z==1:c["empty"]+=1
            lhs=F(0);rhs=defaultdict(F);nodes=Counter()
            for b in divisors(z):
                if len(fac(b))>N or n>X+(911*b+139*d)%(X+1):continue
                a=poly(b,N);k0=len(fac(z//b))
                phase=(-1)**(len(fac(b))+d%5)
                lhs+=phase*sum(comb(k0,j)*w for j,w in enumerate(a))
                for k in divisors(z//b):
                    g=fac(k)
                    if len(g)>2*N or len(g)!=sum(g.values()):continue
                    m=d*b*k
                    if any(b%p==0 for p in g):c["overlap"]+=1
                    assert m//small(m)==d
                    nodes[(m,len(g))]+=1
                    rhs[m]+=phase*a[len(g)]
            assert lhs==sum(rhs.values())
            assert all(w<=comb(N+j,j) for (m,j),w in nodes.items())
    print(h,dict(c))

gold=(1+sqrt(5))/2
def xlog(x):return x*log(x) if x>0 else 0
def ent(v):return xlog(1+v)-xlog(v)
def fee(v):return -xlog(2-v)+xlog(v)+2-2*v if v>1 else 0
C=ent(gold)+fee(gold)
mx=0
for N in range(2,401):
    for j in range(2*N+1):
        v=j/N
        t=1-1/N if j<=N else (2*N-j)/N if j<2*N else 1/N
        assert (2-t)**2+1e-14>=v
        peak=(v-2)*log(t)+v*log(2-t)+2*t-2
        assert peak<=fee(v)+4/N
        assert fee(v)<1e-12
        assert ent(v)+fee(v)<=C+1e-12
        mx=max(mx,ent(v)+fee(v))
print("gold",gold,"sup grid",mx,"maximum",C,"kappa <",1/(3+C))
assert .21499814<1/(3+C)<.21499815
