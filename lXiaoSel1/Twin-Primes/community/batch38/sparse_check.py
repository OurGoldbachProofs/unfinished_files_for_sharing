"""Exact checks of sparse.md. No asymptotic inference from finite rows."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, prod
assert __debug__

def prime(v):
    return v>=2 and not any(v%i==0 for i in range(2,isqrt(v)+1))

def divs(v):
    return [i for i in range(1,v+1) if not v%i]

def mu(v):
    ps=[p for p in divs(v) if prime(p)]
    return 0 if any(v%(p*p)==0 for p in ps) else (-1)**len(ps)

def phi(v):
    return sum(gcd(i,v)==1 for i in range(1,v+1))

def marks(ps,k,delta):
    assert ps and all(prime(p) for p in ps)
    a=[prod(t) for t in combinations(ps,k)]
    total=sum(Q(1,p) for p in ps)
    c=sum(Q(1,v) for v in a)
    assert Q(len(a),1)/c<=max(a)
    draws=tuple(product(ps,repeat=k))
    ok=sum(Q(1,prod(row)) for row in draws if len(set(row))==k)/total**k
    assert ok==factorial(k)*c/total**k
    assert 1-ok<=comb(k,2)*sum(Q(1,p*p) for p in ps)/total**2
    def hit(f):
        return sum(Q(1,v) for v in a if v%f==0)/c
    pi=bad=within=partial=Q(0)
    for u,v in product(a,repeat=2):
        g=gcd(u,v)
        prob=Q(1,u*v)/c**2
        if g>1:
            bad+=prob
            if delta%g==0:within+=prob
            else:partial+=(gcd(g,delta)-1)*prob
        if delta%g==0:pi+=g*prob
    bound=sum(phi(f)*hit(f)**2 for f in divs(abs(delta)) if f>1)
    assert abs(pi-1)<=bad+bound
    assert pi-1+bad-bound==within-partial
    assert bad<=sum(hit(p)**2 for p in ps)
    return c,pi

def periodic():
    """Scaled labels, not the asymptotic boxes. Average over the full period."""
    p,b=673,677   # b=p'
    ps=(7,11,13)
    W=30
    N=W*prod(ps)
    assert prime(p) and prime(b) and p<b
    n=z=0
    values=[]
    for r,t in [(71,29),(89,23),(101,23),(491,29),(29,19),(47,23),(59,29)]:
        # t=r', b=p'. Include marks dividing the difference in twos and singly.
        assert max(ps)<t<r<p and prime(r) and prime(t)
        delta=r-t
        s=2*pow(r,-1,p)%p
        s+=p*((2*pow(t,-1,b)-s)*pow(p,-1,b)%b)
        counts=[[0]*4 for _ in range(4)]
        assert (r*s-2)%p==(t*s-2)%b==0
        for i in range(N):
            x=s+p*b*i
            if gcd(x,6)!=1:continue
            u,v=(r*x-2)//p,(t*x-2)//b
            if gcd(u*v,W)!=1:continue
            j=sum(u%a==0 for a in ps)
            k=sum(v%a==0 for a in ps)
            counts[j][k]+=1
        K=Q(3*(delta%3==0),2)*(1+Q(5*(delta%5==0)-1,16))
        K0=Q(W,phi(W))**2/N
        assert K0*sum(map(sum,counts))==K
        for h in range(1,4):
            c,pi=marks(ps,h,delta)
            first=second=both=0
            for j,k in product(range(4),repeat=2):
                first+=counts[j][k]*comb(j,h)
                second+=counts[j][k]*comb(k,h)
                both+=counts[j][k]*comb(j,h)*comb(k,h)
            assert K0*first==K0*second==K*c
            assert K0*both==K*pi*c**2
            assert K0*(both/c**2-(first+second)/c)+K==K*(pi-1)
            n+=1
            z+=bool(not K)
            if K:values.append(pi)
    assert min(values)<1<max(values)
    print("period, comparisons, zero classes, min/max Pi",N,n,z,min(values),max(values))

def support():
    def A(v,D):
        return sum(mu(d) for d in divs(v) if d<=D)
    n=small=sq=0
    ps=[v for v in range(2,102) if prime(v)]
    for D in [3,5,7,11,19,23,29]:
        for p in ps:
            if p>D:assert A(p,D)==1
            for q in ps:
                if q<p:continue
                v=p*q
                if D*D<v:
                    assert A(v,D)==int(p>D)
                    n+=1
                    small+=p<=D
                    sq+=p==q
                if p<q<=D<v:
                    assert A(v,D)==-1
    # A short-short counterexample outside (7), a positive triple and a short cofactor.
    assert A(5*7,8)==-1
    assert A(3*5*7,8)==-2
    assert all(A(u*31,23)==0 for u in range(2,24))
    print("semiprimes, one short, squares",n,small,sq)

def rates():
    # Exponents multiplied by 10,000.
    for p,r,q,D,loss in ((1600,200,8400,3290,75),(4000,1000,6000,490,300)):
        assert 2*D<q
        assert 2*p+r+2*D==9980
        assert 10000+2*p+r+26<=19026
        assert 2<loss
    # Log powers in the square comparison and the true-prime mixed bound.
    assert 2-12==-10 and 3-12==-9 and -3-9==-12
    assert Q(-12+1,2)<-4
    assert -3-2*Q(3,4)==Q(-9,2)<-4

if __name__=="__main__":
    rates()
    periodic()
    support()
