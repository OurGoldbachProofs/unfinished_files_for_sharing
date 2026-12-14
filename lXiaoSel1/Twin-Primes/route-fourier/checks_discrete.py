"""Numerical regression for round2-discrete.md; not an asymptotic estimate."""
from checks import chars,pset,gcd,ex,log
from math import sqrt

def test(X,W,q):
    P=pset(X)
    assert W<q<X and q in pset(q-1)
    assert (X+2)/W < q <= ((X+2)/W)*(1+log(X)**(-2))
    R=[a for a in range(W) if gcd(a*(a+2),W)==1]
    C=sum(log(p)*log(p+2) for p in P if p+2 in P)
    D=sum(log(p)**2 for p in P)
    h=q-1
    cls=[c for c,d in chars(q)]
    assert len(cls)==h and all(z==1 for z in cls[0].values())
    Z=[[p for p in P if p%W==r] for r in range(W)]
    F=[[sum(log(p)*ex(j*p/q) for p in Z[r]) for j in range(q)] for r in range(W)]
    A2=sum(ex(-2*j/q)*F[(a+2)%W][j]*F[a][j].conjugate()/q for a in R for j in range(q))
    assert abs(A2-C)<1e-6
    B=sum(F[(a+2)%W][0]*F[a][0].conjugate()/q for a in R)
    xx=[[sum(log(p)*c[p%q].conjugate() for p in Z[r])/sqrt(h) for c in cls] for r in range(W)]
    assert abs(sum(abs(x)**2 for row in xx for x in row)-D)<1e-6
    zeta=[1]+[sum(c[j].conjugate()*ex(j/q) for j in range(1,q))/sqrt(q) for c in cls[1:]]
    # All products can be indexed by i-j since checks.local_chars enumerates powers in order.
    tau=[sum(c[j]*ex(-2*j/q) for j in range(1,q)) for c in cls]
    K=[[zeta[i]*zeta[j].conjugate()*tau[(i-j)%h]/h for j in range(h)] for i in range(h)]
    unit=max(abs(sum(K[i][k]*K[j][k].conjugate() for k in range(h))-(i==j)) for i in range(h) for j in range(h))
    assert unit<1e-8
    full,off=0j,0j
    t=[-1/sqrt(q)]+[1]*(h-1)
    for a in R:
        y,x=xx[(a+2)%W],xx[a]
        for i in range(h):
            for j in range(h):
                term=y[i].conjugate()*K[i][j]*x[j]
                full+=t[i]*t[j]*term
                if i and j and i!=j: off+=term
    assert abs(C-B-full)<1e-6
    err=abs(C-B-off.real)
    assert err <= (2/sqrt(q)+1/q+1/h)*D
    print(X,W,q,"A2",abs(A2-C),"A6",abs(C-B-full),"A7 discrepancy",err,
          "B0",B.real,"R_q",-off.real,"unitarity",unit)
if __name__=="__main__":
    test(571,6,97)
    test(632,6,107)
    # A larger W checks multiple residue pairs. W<=log X is needed only for asymptotics.
    test(1406,30,47)
