"""R97y. Directed constant and exact finite support tests. Standard library only."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import isqrt,prod
import sys
ld=Path(__file__).resolve().parents[1]/'long-divisors'
assert sha256((ld/'reclaim52.py').read_bytes()).hexdigest().startswith('0375b378')
sys.path.insert(0,str(ld))
from reclaim52 import floor_rough, K, GRID, DEN
def down(x): return x.numerator//x.denominator
def up(x): return -down(-x)

def costs():
    # Positive slope drops as in LD52 and smooth97.py.
    total=0; w={}
    for i in range(3050,1999,-1):
        v=floor_rough(i)
        if v>total:
            w[i]=F(v-total,DEN)
            total=v
    assert len(w)==992 and (min(w),max(w))==(2057,3048)
    D=10**25
    lo=hi=0; sl=su=D; low=[]; high=[]
    for i in range(4800):
        if i in w:
            nl=sl-up(2*w[i]*hi/K)
            nu=su-down(2*w[i]*lo/K)
            sl,su=nl,nu
        assert 4*D//5<sl<=su<=D
        low.append(sl); high.append(su)
        lo+=sl//GRID
        hi+=(su+GRID-1)//GRID
    assert F(D,lo)<5
    # convolution at 1/2, each cell of length 1/10000
    def lower(z):
        return F(sum(z[j]*z[4999-j] for j in range(200,4800)),GRID*hi*hi)
    def upper(z):
        return F(sum(z[j]*z[4999-j] for j in range(200,4800)),GRID*lo*lo)
    c0=lower(low); c1=upper(high)
    delta=F(1,10**12)
    # L1 translation cost <= 5*delta/2 and normalization adjustment
    # of another 5*delta/2, divided by 1-5*delta/2.
    toll=F(11)*5*delta/(1-5*delta/2)
    v=c0-toll+F('.20570236722')
    print('C0 lower/upper at 1e16:',down(c0*10**16),up(c1*10**16))
    print('toll upper at 1e16:',up(toll*10**16))
    print('gate lower at 1e16:',down(v*10**16))
    return v

def divisors(n,sp):
    a=[1]
    while n!=1:
        p=sp[n]
        old=a[:]; b=1
        while not n%p:
            b*=p; n//=p
            a.extend(d*b for d in old)
    return a

def run():
    assert costs()>F('2.17586184757')
    X=65536; N=2*X+2; D=384; Y=7
    sp=list(range(N+1))
    for p in range(2,isqrt(N)+1):
        if p==sp[p]:
            for k in range(p*p,N+1,p):
                if sp[k]==k: sp[k]=p
    mu=[0,1]; phi=[0,1]
    for n in range(2,N+1):
        p=sp[n]; b=n//p
        mu.append(0 if b%p==0 else -mu[b])
        phi.append((p if b%p==0 else p-1)*phi[b])
    # Exact inverse including p^j, j>1.
    tests=powers=0
    for y in (3,5,7,11,13,17,19):
        b=[0,1]
        for k in range(2,1001):
            p=sp[k]
            b.append(b[k//p]*F(1,p-1) if 2<p<=y else F(0))
            if b[k] and not mu[k]: powers+=1
            if k%2:
                assert sum(b[d]*F(mu[k//d],phi[k//d]) for d in divisors(k,sp))==\
                     (F(mu[k],phi[k]) if sp[k]>y else 0)
                tests+=1
    print('local inverses, non-squarefree local terms:',tests,powers)
    # Toy 2-uniform spline as in smooth97.py. Choose the nearest
    # exponent knot by integer arithmetic: 1000*log_X d=125*log_4 d.
    def cube(x): return max(0,x)**3
    def bump(x): return cube(x)-cube(x-1)-cube(x-2)+cube(x-3)
    R=[0]*(N+1)
    for d in range(1,256):
        if d**25>X**12: break
        t=((d**125).bit_length())//2
        v=mu[d]*sum(bump(a-t)*b for a,b in ((210,1),(290,2),(480,7)))
        for n in range(d,N+1,d): R[n]+=v
    assert R[1]>0
    den=R[1]**2
    C=[0]*(N+1)
    for e in range(1,N+1):
        v=R[e]**2
        for n in range(e,N+1,e): C[n]+=v
    primes=0
    for n in range(1,N+1):
        C[n]=(C[n]-2*den)*mu[n]
        if n>D and sp[n]==n:
            assert C[n]==0
            primes+=1
    count=0
    for n in range(2,N+1):
        if mu[n]:
            assert sum(C[d] for d in divisors(n,sp))==mu[n]*R[n]**2
            count+=1
    print('squarefree, long-prime nulls:',count,primes)
    dg=sha256()
    for h in (-2,2):
        rows=P=Q=M=G=sh=lo=tot=0
        for n in range(X+1,2*X+1):
            if sp[n+h]!=n+h or sp[n]<=Y or not mu[n]: continue
            rows+=1
            tot+=mu[n]*R[n]**2
            P+=sp[n]==n
            for q in divisors(n,sp):
                m=n//q
                if q<=D: sh+=C[q]; continue
                if sp[q]==q:
                    assert C[q]==0
                    continue
                assert sp[n]!=n and q>1 and m*D<2*X and (m==1 or sp[m]>Y)
                M+=m==1; Q+=1; G+=C[q]!=0
                lo+=C[q]; dg.update(f'{h},{q},{m},{C[q]};'.encode())
        assert tot==sh+lo and 0<P<rows and 0<M<Q and G>0
        print(h,'rows/twins/composite long/m=1/live',rows,P,Q,M,G,
              'short/long/total, denom',sh,lo,tot,den)
    print(dg.hexdigest())
if __name__=='__main__': run()
