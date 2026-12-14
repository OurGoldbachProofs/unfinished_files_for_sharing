"""R95-L3: directed rational arithmetic; no floating data in the proof."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import strong_quotient as sq
K,Q,loghi,display,up=sq.K,sq.Q,sq.loghi,sq.display,sq.up
def arctan(x,terms):
    return sum(F((-1)**j,(2*j+1)*x**(2*j+1)) for j in range(terms))
pilo=16*arctan(5,20)-4*arctan(239,7)
C=4+K*(4*F(loghi(2,1),Q)-pilo**2/6-1)+F('.149400042')
assert C<F('4.563423663')
h=F(11,20)
def grid(n=210000,m=40000):
    assert n%10500==0 and n*182%1000==0
    G=[0]*(4*m+1)
    J=[0]*(4*m+1)
    Jm=[0]*(4*m+1)
    for j in range(3*m,4*m):
        v=loghi(j+1-2*m,m)
        G[j+1]=G[j]+up(v,j-m)
        J[j+1]=J[j]+up(v*m,j*(j-m))
        fac=1-2*h*(1-F(3*m,5*j))
        assert fac>0
        Jm[j+1]=Jm[j]+up(fac.numerator*v*m,fac.denominator*j*(j-m))
    # Absolute bound for x<=e; c^(-1) increasing.
    tail=K*2*h*(F(3,20)-F(1,11))**2/(1-F(3,20))
    fixed=h*C+4*F(Jm[4*m],Q)+tail
    print('C, weighted moving, terminal',display(C),display(4*F(Jm[4*m],Q)),display(tail))
    for e in (F(3,100000),F(1,21)):
        price=4*e*fixed + 8*(1-h)*(e+F(2,5)*F(loghi(3*e.denominator,3*e.denominator-5*e.numerator),Q))
        print('e,slope-bound,total',e,display(price/e),display(price))
        if e==F(1,21): low=price
    # L1 only for x>1/21. Full s section loses width 1/21.
    central=long=mid=0
    for j in range(3*m,4*m):
        w1=min(F(2*(j+1)-3*m,10*(j+1)-5*m),F(3*m,5*(j+m)))-F(1,21)
        w2=max(F(0),F(4*m,7*(j+m))-F(69,500))
        w=w1+w2
        assert w1>=0
        mid+=up((J[j+1]-J[j])*w.numerator,w.denominator)
    for i in range(n//21,182*n//1000):
        t=i+1
        if t*500<=69*n:
            ci=F(5*(n-t),3*n-5*t)
            if t*15<=2*n:
                idx=max(3*m,up((3*n-5*t)*m,2*n-10*t))
            else:
                idx=up((9*n-15*t)*m,4*n-15*t)
        else:
            ci=sq.g.c_inv(t,n)
            idx=3*m
        assert idx<=4*m
        r=2*ci*(1+F(G[idx],Q))/K-1
        R=up(r.numerator*Q,r.denominator)
        assert 0<R<Q//4
        central+=Q+sq.rho_int(i,n,R)
        if 25*i<3*n:
            long+=loghi(20*(n-2*i),17*n-15*i)
        if 1000*t in (120*n,138*n,163*n,169*n,182*n):
            # all of mid must have been used by x=1/7, do not print partial.
            if 7*t<n:continue
            terms=[low,F(4*central,n*Q)*K,F(16*mid,Q),F(8*long,n*Q)*K]
            print('end, marked, central, middle, long, sum',F(t,n),*[display(y) for y in terms+[sum(terms)]])
def test(X=2**19):
    # Finite audit with a larger mark cutoff .16, not testing distribution.
    import math
    N=2*X+3
    least=list(range(N))
    for p in range(2,1+math.isqrt(N-1)):
        if least[p]==p:
            for k in range(p*p,N,p):
                if least[k]==k: least[k]=p
    def weight(m):
        ds=[(1,1)]; u=m
        while u>1:
            p=least[u]
            ds+=[(d*p,-s) for d,s in ds]
            while u%p==0: u//=p
        return sum(s*max(0,1-2*math.log(d)/math.log(m))**2 for d,s in ds)
    for shift in (-2,2):
        marks=neg=pairs=tri=0
        for n in range(X+1,2*X+1):
            if least[n+shift]!=n+shift: continue
            p=least[n]
            if p**25>X**4:continue
            m=n//p; r=least[m]; q=m//r
            marks+=1
            f=weight(m)
            if f< -1e-10:neg+=1
            if p==r:continue
            if r==m:
                pairs+=1;assert abs(f-1)<1e-10
            elif q>r and least[q]==q:
                tri+=1
                u=math.log(r)/math.log(m); x=math.log(p)/math.log(n)
                assert abs(f-4*u*(1-u))<1e-10
                ratio=weight(n)/(4*x*(1-x))
                assert ratio<=2*u+1e-10
                assert ratio<=float(h)*f+max(0,2*u-float(h)*f)+1e-10
        print('real check .16: h, marked, negative, pairs, triples',shift,marks,neg,pairs,tri)
if __name__=='__main__':
    grid()
    test()
