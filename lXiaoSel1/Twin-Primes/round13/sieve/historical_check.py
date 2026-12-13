"""Small exact checks for Hua's normalized equation and Pan's signed product.
py -3 -B historical_check.py. This is not a numerical test of any asymptotic.
"""
from fractions import Fraction as F
from math import gcd, isqrt, prod

def prime(j):
    return j>=2 and all(j%r for r in range(2,isqrt(j)+1))

def mu(j):
    n=0
    for r in range(2,j+1):
        if j%r==0 and prime(r):
            if j%(r*r)==0:
                return 0
            n+=1
    return (-1)**n

def count(N):
    h=prod(r for r in range(2,isqrt(N)+1) if prime(r))
    phi=printed=F(0)
    for d in range(1,N+1):
        if h%d or N%d:
            continue
        M=N//d
        ds=[j for j in range(1,M+1) if h%(d*j)==0]
        for a in ds:
            for b in ds:
                if gcd(a,b)>1:
                    continue
                def z(x):
                    return F(M,a*b)+1-(F(pow(b,-1,a)*x,a)%1)-(F(pow(a,-1,b)*x,b)%1)
                assert z(M)==sum((M-a*i)%b==0 for i in range(1+M//a))
                phi+=mu(a)*mu(b)*z(M)
                printed+=mu(a)*mu(b)*z(N)
    assert phi==sum(gcd(h,i*(N-i))==1 for i in range(1,N))
    return phi,printed

for N in range(14,126,2):
    s=count(N)
    if s[0]!=s[1]:
        print('Hua: even N, correct sifted count, formal pair of N substitutions:',N,*s)
        break
else:
    raise AssertionError('no distinguishing example found')

# Pan: coefficients encoded as the factorization vector of the signed log.
def log_vec(j):
    return {p:sum(j%p**k==0 for k in range(1,j.bit_length()+1)) for p in range(2,j+1) if prime(p) and j%p==0}

def moblog(j,D,N=1):
    out={}
    for d in range(D+1,j+1):
        if j%d==0 and gcd(d,N)==1:
            for p,k in log_vec(d).items():
                out[p]=out.get(p,0)+mu(d)*k
    return {p:k for p,k in out.items() if k}

assert moblog(6,0,32)=={3:-1}
assert moblog(15,4)=={3:1}
assert moblog(17,4,32)=={17:-1}
assert 5*3+17*1==32 and gcd(17,32)==1
print("Pan: restricted complete on 6 at N=32 is -log 3; double long (15,17) term -log 3 log 17")

X=10000
m,n=109*179,13*19*79
assert X<m<n<=2*X and n-m==2
assert all(prime(p) for p in [109,179,13,19,79])
def marker(j):
    v=0
    for d in range(1,j+1):
        if j%d: continue
        if d**100<=X**48: v+=mu(d)
        else: assert d**100>=X**49  # no divisor in the unspecified transition
    return v

assert marker(m)==1 and marker(n)==-2
print("M_chi: fixed gap 2",m,n,marker(m),marker(n))
