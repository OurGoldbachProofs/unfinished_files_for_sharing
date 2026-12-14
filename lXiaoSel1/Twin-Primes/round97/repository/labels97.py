"""R97r-G. Deterministic error budgets, no rounding to nearest."""
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'audit41'))
from tests41 import ln,fac,comb,ceil,floor,fmt
from itertools import product
assert __debug__
a,b,c=F('.182'),F('.206'),F('.01')
E,F1=F('.5614594835668851'),F('.5614594835668852')
G=4*(b-a)*(1-(a+b)/2)
G2=16*((b**2-a**2)/2-2*(b**3-a**3)/3+(b**4-a**4)/4)
def levels(x,u,k):
    v=(293 if u==1 else 93)-k*x
    return v//10
def lbl(x,u,r,m):
    A,B=ln(F(x,10))
    A=F(floor(A*10**23),10**23)
    B=F(ceil(B*10**23),10**23)
    t=0
    for i in range(m+1):
        s=levels(x,u,i)
        assert s>=2
        W=sum(comb(i,k)*(1+k/A)**r for k in range(i+1))
        t+=W*2*B**i/(fac(s)*fac(i))
    t+=F('.562')*(W+(1+m/A)**r)*B**m/fac(m)
    return G**u/c/fac(u)*t
def center(x,u):
    A,B=ln(F(x,10))
    assert B<1
    v=sum(F(2,fac(levels(x,u,i)))*k for i,k in enumerate((1,1/A-2,1)))
    return (G2 if u==1 else G**2)*v/c
def check_bounds():
    for x,u,r,m,rhs in ((11,1,1,24,'1.37e-25'),(11,1,2,24,'5.04e-24'),
        (20,1,1,13,'9.66e-7'),(20,1,2,13,'1.051e-5'),
        (11,2,1,6,'9.71e-5'),(11,2,2,6,'.00198')):
        t=lbl(x,u,r,m)
        assert t<F(rhs)
        print('weighted TV L1',x,u,r,m,'<',rhs)
    A,B=ln(F(11,10))
    assert A>0 and B<F('0.5')
    f=center(11,1);g=center(11,2)
    print("intervals diagonal/offdiagonal/full")
    for x,delta in ((G2,f),(G**2,g),(G2+G**2,f+g)):
        low=x*E/(c*B)-delta
        high=x*F1/(c*A)+delta
        print(fmt(low,12),fmt(F(ceil(high*10**12),10**12),12))
    assert G**2*E/(c*B)-g>F('3.5263')
    assert (G2+G**2)*E/(c*B)-f-g>F('32.0199')
    assert (G2+G**2)*F1/(c*A)+f+g<F('32.0211')
def stress():
    # Finite rows with arbitrary errors at all ranks, not assuming independence.
    N=8
    k=[i.bit_count()for i in range(1<<N)]
    U=[[j for j in range(1<<N)if i&j==i]for i in range(1<<N)]
    n=0
    for r in [1,2]:
        w=[(1+9*i)**r for i in range(N+1)]
        W=[sum(comb(i,t)*w[t]for t in range(i+1))for i in range(N+1)]
        for m in range(r,N+1):
            for u,v in product(range(1,11),repeat=2):
                # Two nonnegative measures with deliberate zeros
                x=[(19*i*i+u*i+v)%29 for i in range(1<<N)]
                y=[((u+v*i+1)%17)*max(0,6-k[i]) for i in range(1<<N)]
                M=[sum(x[j]for j in I)for I in U]
                P=[sum(y[j]for j in I)for I in U]
                t=sum(w[K]*abs(a-b) for K,a,b in zip(k,x,y))
                cap=sum(W[K]*abs(a-b) for K,a,b in zip(k,M,P)if K<=m)
                cap+=(W[m]+w[m])*sum(b for K,b in zip(k,P)if K==m)
                assert t<=cap
                n+=1
    print('non-product tests',n)
if __name__=='__main__':check_bounds();stress()
