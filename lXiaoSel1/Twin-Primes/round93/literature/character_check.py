"""Finite identities only; not a proof of the sheaf or asymptotic statements."""
from itertools import product, combinations
from math import isqrt, prod, gcd
assert __debug__

def prime(n):
    return all(n%j for j in range(2,isqrt(n)+1))
def split(p):
    m=p-1
    q=next(q for q in range(1+p*m,10**7,p*m) if prime(q))
    def root(n):
        fac=[j for j in range(2,n+1) if n%j==0 and prime(j)]
        return next(a for i in range(2,q) if all(pow((a:=pow(i,(q-1)//n,q)),n//j,q)!=1 for j in fac))
    z,w=root(p),root(m)
    zeta=[pow(z,i,q) for i in range(p)]
    psi=[pow(w,i,q) for i in range(m)]
    xi=next(i for i in range(2,p) if len({pow(i,j,p) for j in range(m)})==m)
    G=[pow(xi,j,p) for j in range(m)]
    return q,zeta,psi,G
def gauss(p,k,r):
    # Compare d-fold constrained kernel and direct unnormalized Mellin product,
    # then compare edge indicators via all affine frequencies over the splitting field.
    q,z,w,G=split(p); m=p-1; d=len(k); I=range(m)
    b=[i+1 for i in range(d)]
    g=lambda i,u:sum(z[b[i]*G[t]%p]*w[u*t%m] for t in I)%q
    val=[prod(g(i,k[i]*s+r[i]) for i in range(d))%q for s in I]
    direct=[0]*m
    for tt in product(I,repeat=d):
        x=sum(i*j for i,j in zip(k,tt))%m
        direct[x]+=z[sum(i*G[j] for i,j in zip(b,tt))%p]*w[sum(i*j for i,j in zip(r,tt))%m]
    direct=[a%q for a in direct]
    assert all(sum(direct[x]*w[x*s%m] for x in I)%q==val[s] for s in I)
    assert all((sum(val[s]*w[-x*s%m] for s in I)-m*direct[x])%q==0 for x in I)
    additive=[sum(direct[t]*z[l*G[t]%p] for t in I)%q for l in range(p)]
    assert all((sum(z[-l*G[t]%p]*additive[l] for l in range(p))-p*direct[t])%q==0 for t in I)
    print('Gauss',p,q,k,'nonzero fibre count',sum(bool(t) for t in direct),'expected support cap',m//gcd(m,*k))

def determinant(A):
    if len(A)==0: return 1
    return sum((-1)**j*x*determinant([row[:j]+row[j+1:] for row in A[1:]]) for j,x in enumerate(A[0]) if x)
def vertices():
    # All 64 coordinate projections of an example with two disjoint extra vertices.
    lens=[[2,-2],[2],[2],[2],[3],[2]]
    V=[(1,3,-4,0,0,0),(0,0,0,1,-2,3)]
    B=[sum(map(abs,T)) for T in lens]
    hull=[tuple(t*int(i==j) for i in range(len(B))) for j,col in enumerate(lens) for t in col]+V
    for mask in range(2**len(B)):
        I=[i for i in range(len(B)) if mask>>i&1]
        rows=[[v[i] for i in I] for v in hull]
        L=sum(abs(determinant(A)) for A in combinations(rows,len(I)))
        R=1
        for v in V:
            C=[i for i in I if v[i]]
            R*=prod(B[i] for i in C)+sum(abs(v[j])*prod(B[i] for i in C if i!=j) for j in C)
        assert L==R
    print('projected determinant sums',2**len(B),'last',L)
def cover():
    # For each field a single index for four unrelated twists, not a product of indices.
    for m in (6,10,12,16,18,30):
        a=(2,6,-4,0)
        # v1 + 3v2 - 2v3 = 0 mod m/2.
        A=[[m//2,0,0,0],[-3,1,0,0],[2,0,1,0],[0,0,0,1]]
        assert abs(determinant(A))==m//gcd(m,*a)
        assert all(sum(x*y for x,y in zip(row,a))%m==0 for row in A)
        assert sum(sum(x*y for x,y in zip(v,a))%m==0 for v in product(range(m),repeat=3))==m**3//abs(determinant(A))
    print('Kummer indices',6)

vertices(); cover()
for p in (7,11,13,19,31):
    gauss(p,(2,-4),(1,-1))
    gauss(p,(1,1,-1),(0,0,0))
    gauss(p,(p-1,-2,4),(2,-2,3))

