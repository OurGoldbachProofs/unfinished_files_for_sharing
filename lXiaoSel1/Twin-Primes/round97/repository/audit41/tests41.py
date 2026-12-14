"""41 audit supplement. Offline integer checks only; not a Lean replay."""
from fractions import Fraction as F
from math import factorial as fac,comb,prod,gcd
from itertools import product,combinations
assert __debug__

def ln(x):
    y=(x-1)/(x+1)
    assert 0<y<1
    lo=2*sum(y**j/j for j in range(1,60,2))
    return lo,lo+2*y**61/(61*(1-y*y))
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def fmt(x,n=16):
    y=floor(x*10**n);return '%d.%0*d'%(y//10**n,n,y%10**n)
def show(name,lo,hi,n=16):
    assert lo<=hi
    print(name,fmt(lo,n),fmt(F(ceil(hi*10**n),10**n),n))

def moments():
    M=128;u,v=ln(F(2))
    Z=sum(F(1,j) for j in range(1,M+1))-F(1,2*M)
    # Consecutive enveloping truncations of H_M - log M -- see notes.
    Z+=F(1,12*M**2)-F(1,120*M**4)+F(1,252*M**6)-F(1,240*M**8)
    g0,g1=Z-7*v,Z-7*u+F(1,132*M**10)
    def ex(t,n):return sum((-t)**i/fac(i) for i in range(n+1))
    e0,e1=ex(g1,25),ex(g0,26)
    assert F('.5614594835668851')<e0<e1<F('.5614594835668852')
    # If needed retain only directed decimal bounds to keep integers small.
    e0=F(floor(e0*10**22),10**22);e1=F(ceil(e1*10**22),10**22)
    a,b=F('.182'),F('.206')
    A,B=ln(F(11,10));A=F(floor(A*10**24),10**24);B=F(ceil(B*10**24),10**24)
    W=400*(b-a)*(1-(a+b)/2)
    assert W==F('7.7376')
    lo=[];hi=[]
    for i in range(15):
        s=29-ceil(F(11*i,10))
        assert s>=13 and b+i*F('.011')+s*F('.01')<=F('.496')
        lo.append(W*(e0-F(2,fac(s)))*A**i/fac(i))
        hi.append(W*(e1+F(2,fac(s)))*B**i/fac(i))
    def partial(k,s):
        # k selected, at most s additional hits.  s odd minorizes.
        total=0
        for d in range(s+1):
            coef=comb(d+k,k)*(-1)**d
            total+=coef*(lo[d+k] if (d%2==0)==(s%2==1) else hi[d+k])
        return total
    def exactly(k):
        s=14-k
        return partial(k,s-1+s%2),partial(k,s-s%2)
    u,v=exactly(0)
    x,y=exactly(1)
    assert 0<u<v<lo[0] and 0<x<y<lo[1]
    show("all I marks L0",lo[0],hi[0])
    show("N0",u,v);show("N1",x,y)
    show("N1 crude s1/s2",partial(1,1),partial(1,2),10)
    show("M1 in I at j=1 (positive, contributes negatively)",2*(1/B-1)*x,2*(1/A-1)*y)
    show("M1 in I at j>=1",2*(lo[1]/B-hi[0]+u),2*(hi[1]/A-lo[0]+v))
    show("M1 in I at j>=2",2*((lo[1]-y)/B-hi[0]+u+x),2*((hi[1]-x)/A-lo[0]+v+y))
    print("widths < 1e-19?",v-u<F(1,10**19), y-x<F(1,10**19))
    mu0,mu1=lo[1]/hi[0],hi[1]/lo[0]
    assert 2*hi[2]/lo[0]<4*mu0**2 and 0<mu0<mu1<F(1,4)
    show("IA occupancy bound",mu0-2*mu0**2,mu1-2*mu1**2)
    show("BI/BF occupancy bound",(lo[1]-hi[2])/hi[0],(hi[1]-lo[2])/lo[0])
    show("actual occupancy bound",1-v/lo[0],1-u/hi[0])
    show("exactly 1 joint mu",x/hi[0],y/lo[0])

def overlap():
    # Verify literal product condition of M6; compare bad LCM variant at valuation one.
    P=(2,3,5,7,11)
    powers=[a for i in range(len(P)+1) for a in combinations(P,i)]
    B=[prod(b) for b in powers]
    ct=0
    for ee in product(range(3),repeat=len(P)):
        n=prod(r**v for r,v in zip(P,ee))
        arr=[0]*(len(P)+1)
        for r in P:
            for a,b in zip(powers,B):
                if n%(r*b)==0:arr[len(a)]+=(-1)**len(a)
        v=0;t=int(sum(ee)==1)
        for s,x in enumerate(arr):
            v+=x
            assert (v-t)*(-1)**s>=0
            ct+=1
            if max(ee)<=1:
                j=sum(ee)
                assert v==sum((-1)**i*(i+1)*comb(j,i+1)for i in range(s+1))
        assert v==t
    print('M6 product and signs regressions:',ct)

def mx():
    R=[(h,b)for h,b in product(range(5),repeat=2) if gcd(b*h*(h+2)*(b*h+2)*(b*(h+2)-2),5)==1]
    def E(f):return F(sum(f(h,b)for h,b in R),len(R))
    for x in product(range(-2,3),repeat=5):
        ax=E(lambda h,b:x[h])
        var=E(lambda h,b:(x[h]-ax)**2)
        if not var:continue
        # best b score is conditional mean.
        B={j:F(sum(x[h]for h,b in R if b==j),sum(b==j for h,b in R)) for j in set(b for _,b in R)}
        var2=E(lambda h,b:(B[b]-ax)**2)
        if var2*18==11*var:
            print("MX",R,x,B,var2/var);return
    raise AssertionError

if __name__=='__main__':moments();overlap();mx()
