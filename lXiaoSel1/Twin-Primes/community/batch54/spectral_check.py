"""Finite algebra and rational exponent checks for spectral.zh.md."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt

def divpoly(a, b):
    a = list(a)
    out = [0] * max(1, (len(a)-len(b)+1))
    for n in range(len(a)-len(b), -1, -1):
        q = a[n+len(b)-1]
        out[n] = q
        for j, w in enumerate(b):
            a[n+j] -= q*w
    return out, a

cp = {}
def cyclo(n):
    if n not in cp:
        a = [-1] + [0]*(n-1) + [1]
        for d in range(1, n):
            if n%d == 0:
                a, r = divpoly(a, cyclo(d))
                assert not any(r)
        cp[n] = a
    return cp[n]

def isprime(n):
    return n>1 and all(n%d for d in range(2, isqrt(n)+1))

def verify_jacobi():
    js, maps = 0, 0
    for l in (5, 7, 11, 13, 17, 19, 23):
        n = l-1
        g = next(g for g in range(2,l) if len({pow(g,k,l) for k in range(n)})==n)
        log = {pow(g,k,l):k for k in range(n)}
        phi = cyclo(n)
        for i,k,B in product(range(1,n),range(1,n),range(l)):
            h = [0]*n
            for x in range(l):
                y=(x+B)%l
                if x and y:
                    h[(-i*log[x]-k*log[y])%n]+=1
            sq = [sum(h[z]*h[(z-d)%n] for z in range(n)) for d in range(n)]
            target = ((l-1)**2 if (i+k)%n==0 else 0) if not B else (
                       1 if (i+k)%n==0 else l)
            sq[0] -= target
            _,rr = divpoly(sq,phi)
            assert not any(rr), (l,i,k,B,h,sq)
            js+=1
            for A in (1,g,pow(g,2,l)):
                h2=[0]*n
                for x in range(l):
                    y=(A*x+B)%l
                    if x and y:
                        h2[(-i*log[x]-k*log[y])%n]+=1
                shift=i*log[A]%n
                assert h2==[h[(j-shift)%n] for j in range(n)]
                maps+=1
    return js,maps

def four_term():
    tested=0
    for m,l in ((6*11,5),(6*11*13,7),(6*17*19,11)):
        assert gcd(m,l)==1 and isprime(l)
        U=tuple(n for n in range(m) if gcd(n,m)==1)
        for a in U[:12]:
            allowed=[b for b in U if b%6==a%6]
            cut=Q(1,len(allowed)); inv=Q(1,l-1)
            mat={(b,c): (1+19*b+23*c+b*c)%47 for b in U for c in range(1,l)}
            C=[sum(mat[b,c] for b in allowed) for c in range(1,l)]
            D=[mat[a,c] for c in range(1,l)]
            A,B=sum(D),sum(C)
            prin=[inv*A]*(l-1)
            lo=[cut*(z-inv*B) for z in C]
            hi=[d-b-c for d,b,c in zip(D,prin,lo)]
            assert sum(lo)==sum(hi)==0
            assert all(prin[i]+hi[i]+lo[i]==D[i] for i in range(l-1))
            assert sum(abs(h) for h in hi)<=2*(A+cut*B)
            tested+=l-1
    return tested

p, pp, u, rp, b = map(Q, (".159", ".1598", ".299", ".0159", ".010"))
k=p+u+rp
assert k+b==Q(".4839")<Q(".484")
assert rp+b<Q(".026")
assert rp+b>Q(".0258")
assert Q(1)-k>Q(".526")
assert 2*b-Q(".526")<Q("-.505")
right=[1+b+Q(".484")+Q(".5"),2+b-pp/2,2+b-Q(".0258")]
assert max(right)==Q("1.994")
assert 2+b-Q(".0258")==Q("1.9842")
assert (2+max(right))/2==Q("1.997")
assert 2-b/2==Q("1.995") and 2-b==Q("1.990")
print("CRT terms",four_term(),"Jacobi squares and changes",*verify_jacobi())
print("right energy",*[str(t) for t in right],"left",Q("1.9842"),
      "paid after pairing",Q("1.997"),"Jacobi regular/exceptional",Q("1.995"),Q("1.990"))
