"""R96-L2: integer-label transfer. Directed rational prices + finite local checks."""
from fractions import Fraction as F
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round95'/'literature'))
from conditional import K,Q,loghi,display,up,sq,C
assert __debug__
def price():
    a=F(1,15)
    h=F(11,20)
    fixed=h*C+F('.013701723')+F('.014655599')
    assert fixed+(1-h)*2*F(14,8)<F('4.113240337')
    for e in (F(1,21),F(1,19),F(1,15)):
        total=4*e*fixed+8*(1-h)*(e+F(2,5)*F(loghi(3*e.denominator,3*e.denominator-5),Q))
        print('marked bound up to',e,display(total))
        if e==a:low=total
    # Continue R95-L1 on [1/15,.182].
    n,m=210000,40000
    G=[0]*(4*m+1)
    mid=0
    for j in range(3*m,4*m):
        v=loghi(j+1-2*m,m)
        G[j+1]=G[j]+up(v,j-m)
        delta=up(v*m,j*(j-m))
        w1=min(F(2*(j+1)-3*m,10*(j+1)-5*m),F(3*m,5*(j+m)))-a
        w2=max(F(0),F(4*m,7*(j+m))-F(69,500))
        w=w1+w2
        assert w1>=0
        mid+=up(delta*w.numerator,w.denominator)
    central=long=0
    for i in range(n//15,182*n//1000):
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
def local():
    N=600
    least=list(range(N*N+5))
    for p in range(2,N+1):
        if least[p]==p:
            for i in range(p*p,len(least),p): least[i]=min(least[i],p)
    def factors(n):
        while n>1:
            yield least[n]
            n//=least[n]
    def phi(n):
        for p in set(factors(n)):n=n//p*(p-1)
        return n
    def mu(n):
        v=list(factors(n))
        return (-1)**len(v) if len(set(v))==len(v) else 0
    def c(A,k):
        if k==1:return F(1)
        p=least[k]
        if A%p:return F(0)
        ans=F(1,p)
        while k%p==0:k//=p;ans/=p-1
        return ans*c(A,k)
    for A in range(1,N,2):
        S=F(1);C0=F(1)
        for p in set(factors(A)):
            S*=F(p-1,p-2)
            C0*=F((p-1)**2,p*(p-2))
        assert C0/phi(A)==S/A
        for d in range(1,N,2):
            v=F(0)
            for e in range(1,1+math.isqrt(d),2):
                if d%e:continue
                v+=c(A,e)*F(mu(d//e),phi(d//e))
                if e*e!=d:v+=c(A,d//e)*F(mu(e),phi(e))
            assert v==F(phi(A)*mu(d),phi(A*d))
    print('Euler pairs', (N//2)**2)
    X=2**17
    for h in (-2,2):
        marks=collisions=neg=0
        for A in range(1,200,2):
            for m in range(X//A+1,2*X//A+1):
                if least[A*m+h]!=A*m+h:continue
                f=list(factors(m));primes=set(f);marks+=1
                collisions+=math.gcd(A,m)>1
                ds=[(1,1)]
                for p in primes:ds+=[(d*p,-s) for d,s in ds]
                val=sum(s*max(0,1-2*math.log(d)/math.log(m))**2 for d,s in ds)
                if len(f)==1:assert val==1
                if len(f)==2 and f[0]!=f[1]:
                    u=math.log(f[0])/math.log(m)
                    assert abs(val-4*u*(1-u))<1e-11
                    assert 2*u<=.55*val+max(0,2*u-.55*val)+1e-11
                if val< -1e-10:neg+=1
        print('true rows (wide markers)',h,marks,collisions,neg)
if __name__=='__main__':
    price()
    local()
