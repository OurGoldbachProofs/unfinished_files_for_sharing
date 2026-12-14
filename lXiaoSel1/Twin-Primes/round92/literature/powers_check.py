"""R92b. Integer incidences plus reduction of exact sums at a splitting prime.
This tests identities, not error terms over the complex numbers."""
from math import isqrt, gcd
from collections import Counter

def prime(x):
    return x>1 and all(x%i for i in range(2,isqrt(x)+1))
def primitive(p):
    primes=[t for t in range(2,p) if (p-1)%t==0 and prime(t)]
    return next(a for a in range(2,p) if all(pow(a,(p-1)//r,p)!=1 for r in primes))

for p in [7,13,31,37,61,73]:
    m=p-1
    xi=primitive(p)
    z=[pow(xi,i,p) for i in range(m)]
    ind={x:i for i,x in enumerate(z)}
    P=[(ind[t],ind[(1-t)%p]) for t in range(2,p)]
    assert len({((x-u)%m,(y-v)%m) for x,y in P for u,v in P if x!=u})==len(P)*(len(P)-1)
    Q=next(q for q in range(p*m+1,10000000,p*m) if prime(q))
    w=primitive(Q)
    e=[pow(w,(Q-1)//p*i,Q) for i in range(p)]
    f=[pow(w,(Q-1)//m*i,Q) for i in range(m)]
    def t(k,l,c=1,a=0,sign=1):
        return sum(f[sign*(a*j**3+k*j*j+l*j)%m]*e[sign*c*x%p]
                        for j,x in enumerate(z))%Q
    M=[sum(pow(t(k,l)*t(k,l,sign=-1),3,Q) for l in range(m))%Q for k in range(m)]
    checks=0
    for g in range(1,m+1):
        if m%g:continue
        n=m//g
        C=T=E=0
        for i in range(m):
            for j in range(m):
                q=n//gcd(2*i,2*j,n)
                T+=m*m//q
                if not i or not j or not (i+j)%m:
                    C+=m*m if not (i or j) else m
                    continue
                A,B=z[i],z[j]
                t1=(A-1)*pow(A*B-1,-1,p)%p
                t0=t1*B%p
                x0,y0=ind[t0],ind[(1-t0)%p]
                assert ((x0-ind[t1])%m,(y0-ind[(1-t1)%p])%m)==(j,-i%m)
                r=sum(2*(i*(x-x0)+j*(y-y0))%n==0 for x,y in P)
                assert q*(p*r-m*m//q)==p*(q*r-(m-1))-1
                if p<=13:
                    assert r==sum((2*(i*x+j*y+i*i+i*j+j*j))%n==0 and
                        ((A-1)*z[x]+(B-1)*z[y]+z[(-i-j)%m]-1)%p==0
                        for x in range(m) for y in range(m))
                C+=r;E+=1
        assert E==len(P)*(len(P)-1)
        assert (sum(M[::g])-m*n*(p*C-T))%Q==0
        if n==1:assert T==m**4 and m*(p*C-T)==1+(m-1)*p**3
        checks+=1
    for a in {0,1,2,3,m//2}:
        b,l,c=5,7,-2
        assert Counter(3*a*h%m for h in range(m))==Counter({j:gcd(3*a,m) for j in range(0,m,gcd(3*a,m))})
        lhs=t(b,l,c,a)*t(b,l,c,a,-1)
        rhs=m+sum(f[(a*h**3+b*h*h+l*h)%m]*t(3*a*h,3*a*h*h+2*b*h,c*(z[h]-1))
                  for h in range(1,m))
        assert (lhs-rhs)%Q==0
    print('p',p,'root',xi,'split',Q,'subgroups',checks,'sixth residue',sum(M)%Q,
          'cubic leaders',len({0,1,2,3,m//2}),'PASS')

