"""Finite lattice analogue for (4), and checks of the front direction. No prime inference."""
from fractions import Fraction as F
from math import comb,factorial,exp,sqrt,log
from root97 import parts,diff
from collections import Counter,defaultdict
assert __debug__

def lattice(N=26):
    cases=0
    for n in range(8,N+1):
        for m in (1,2,3):
            # Mid labels m+1 to m+2. Second label band m+3 to m+4.
            mu=sum((F(1,a) for a in range(m+1,m+3)))
            nu=sum((F(1,a) for a in range(m+3,m+5)))
            w=defaultdict(int)
            for p in parts(n):
                den=1
                for a,c in Counter(p).items():
                    den*=a**c*factorial(c)
                ds=diff(p,m)
                if ds:
                    j=sum(m<a<=m+2 for a in p)
                    k=sum(m+2<a<=m+4 for a in p)
                    val,rem=divmod(factorial(n),den)
                    assert not rem
                    w[j,k]+=val*ds**2
            for a in range((n-m)//(m+2)+1):
                for b in range((n-m-a*(m+2))//(m+4)+1):
                    mom=sum(u*comb(j,a)*comb(k,b) for (j,k),u in w.items())
                    assert F(mom,factorial(n)*m)==mu**a*nu**b/(factorial(a)*factorial(b))
                    cases+=1
    print("integer square; one/two-band factorial tests",cases)

def event():
    n=0
    for k in range(3,31):
        for i in range(1,k):
            for N in range(k+1):
                for M in range(8):
                    for rem in range(3):
                        z=F(5,2)
                        T=F(5,2)
                        if abs(M-z)>T:continue
                        value=i+N+M+rem>=k+2
                        assert (N>=k+2-i-z+T)<=value<=(N>=k+2-i-z-T-2)
                        n+=1
    print("threshold inclusions",n)
    
def parameters():
    n=0
    for base in range(30,52,2):
        k=2**base
        for i in (base, int(sqrt(k)), int(sqrt(k)*log(k)**.2)):
            for v in (-2,-1,0,1,2):
                w0=k-i+v*sqrt(k)
                zeta=(w0+1)/sqrt(i)
                assert zeta>15 and 100/k**3<1/8 and 3/8<1
                assert .099<min(.1-2.4e-6,.5-20e-6)
                assert log(2*exp(1)*2/100)*100<-100
                assert 1/25*k<w0-1<w0+1<16/5*k
                for w in (w0-1,w0,w0+1):
                    lam=w+log(8)-4*log(k)-zeta
                    assert k/2<lam<2*k
                    assert -(w+log(8))< -4*log(k)-zeta
                T=sqrt(k)*i**(-1/8)
                assert T*T/(2*(zeta+T))>i**.25/4
                n+=1
    print("large-k parameter path checks",n)
    print("i~sqrt(k), v=0, normalization by k (not w0)",exp(-1)/2)
    
if __name__=="__main__":
    lattice()
    event()
    parameters()
