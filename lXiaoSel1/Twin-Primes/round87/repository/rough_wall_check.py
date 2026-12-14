"""Two-sided rough wall. Exact finite identities, not an asymptotic test."""
from fractions import Fraction as F
from math import factorial, gcd, prod
from itertools import combinations
from collections import Counter, defaultdict

def check(u,r,g,x0,y0,err):
    lam=F(4*r+4,u); s=u//2-4*r-7; lo=F(s,u)
    b=4*F(7,5)**(2*r)/factorial(2*r)/(1-F(7,5)**2/((2*r+1)*(2*r+2)))
    eps=4*u**4*b/(1-b)+F(7*u**4,factorial(s))
    assert (eps<err and 2*lo+lam==1-F(4*r+10,u) and F(40,u)<g-1)
    def tests(x,y):
        P,S=max(F(1,2),x+lam),max(F(1,2),y)
        a,b=10*P+5*S,243*P+146*S
        assert a<=8-F(1,1000) and b<=207-F(1,1000)
        return float(a),float(b)
    # For x+y<=g with y>=lo, worst y below .5 is lo, and above .5 is .5.
    vals=[tests(g-y,y) for y in (lo,F(1,2))]
    print(u, r, float(lam), float(lo), float(eps),vals,tests(x0,y0))
check(4096,15,F('1.017'),F('.532'),F('.501'),F('5e-13'))
check(10000,20,F('1.032'),F('.54'),F('.501'),F('1.4e-25'))
for y in [F('.50')]:
    # Limiting margin de<=X^1.048, eventually also with the o(1) guard.
    assert 10*(F('1.048')-y)+5*y<8-F('0.001')
    assert 243*(F('1.048')-y)+146*y<207-F('0.001')

def fac(n):
    a=[]
    for p in range(2,n+1):
        if p*p>n: break
        while n%p==0:
            a.append(p); n//=p
    if n>1: a.append(n)
    return a
def ss(B,k):
    return sum(((-1)**j*len(list(combinations(B,j)))) for j in range(k+1))
for k in [2,4,6]:
    for m in range(17):
        T=list(range(m))
        assert ss(T,k-1)<=int(m==0)<=ss(T,k)

def factors(d):
    a=fac(d)
    return (len(a)==len(set(a)))*(-1)**len(a)
def conv(n,Y,D):
    A,J=Counter(),Counter()
    for d in range(1,n+1):
        if n%d or any(p<=Y for p in fac(d)): continue
        (A if d<=D else J).update({p:factors(d)*a for p,a in Counter(fac(n//d)).items()})
    return A,J
def add(*R):
    C=Counter()
    for z in R:C.update(z)
    return Counter({k:v for k,v in C.items() if v})
def mul(R,S,k=1):
    C=Counter()
    for p,x in R.items():
        for q,y in S.items():C[tuple(sorted((p,q)))]+=k*x*y
    return C
def signed(n,Y,D):
    A,J=conv(n,Y,D)
    v=set(fac(n))
    C=Counter({next(iter(v)):1}) if len(v)==1 else Counter()
    assert add(A,J)==C
    return A,J,C
X,Y,D=1024,5,23
for h in (2,-2):
    T=Counter(); P=Counter(); count=0
    for n in range(X+1,2*X+1):
        m=n+h
        if any(p<=Y for p in fac(n)+fac(m)):continue
        A,J,C=signed(n,Y,D); E,K,B=signed(m,Y,D)
        T=add(T,mul(A,B),mul(C,E),mul(A,E,-1),mul(J,K))
        P=add(P,mul(C,B))
        count+=1
    assert P==T
    print(h,'both rough, nonzero prime-power pairs',count,len(P))
    for d,e in ((7,13),(11,17),(13,19)):
        Q=2*d*e*3*5
        real=[n for n in range(1,Q+1) if n%2 and n%d==0 and (n+h)%e==0 and gcd(n*(n+h),15)==1]
        assert F(len(real),Q)==F(1,2*d*e)*F(1,3)*F(3,5)
        for a,c in ((1,1),(3,5),(5,3),(15,1),(1,15)):
            A=d*a; B=e*c
            assert [n for n in range(1,2*A*B+1) if n%2 and n%A==0 and (n+h)%B==0]==[A*((B-h*pow(A,-1,B))%(2*B))]
print('PASS')
