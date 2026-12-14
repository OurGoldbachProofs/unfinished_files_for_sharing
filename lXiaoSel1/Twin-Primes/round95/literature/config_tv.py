"""Configuration TV: arithmetic bounds, moment checks, finite sample (Python 3)."""
from fractions import Fraction as F
from math import log, factorial as fac
from collections import defaultdict
from itertools import combinations
assert __debug__
# 1.77936 < e^gamma < 1.79 via H_n-log(n+1)<gamma<H_n-log n,
# with 2000 rather than taking a limit of numerical quadrature.
n=2000
w=sum(F(1,i) for i in range(1,n+1))
assert w<9
# avoid large powers of an unreduced giant fraction
L=F((w*10**10)//1,10**10); R=L+F(1,10**10)
EL=sum(L**j/fac(j) for j in range(80)); ER=sum(R**j/fac(j) for j in range(80))+2*R**80/fac(80)
assert (n+1)/EL < F('.562') and ER/n < F('1.79')
c=F('1.13')
assert F('.562')/(2*(F('.249')-F('.000001')))<c
assert (F('.57')+F(1,120))/2<F('.2892')
assert sum(2*F(1,3)**(2*i+1)/(2*i+1) for i in range(10))>F('.69')
# third-difference weights: sum z_1 z_2 z_3 2^(j-2) = 1 over the ordered simplices.
m2=F(2,3)/3
m3=F(5,9)/3+F(2,3)
assert m2==F(2,9) and m3==F(23,27)
z=F('.924')
assert z*z>=m3
high=1+c+(c-1)*z/2+z*z/(4+2*z)
pair=(1+c+c/36+F('.79')+(1+c)/18)/2
assert high<F('2.3361') and pair<F('1.535')
assert 80*F('.2892')*(high+pair)<F('89.6')
print('upper values for high, pair, total:',float(high),float(pair),float(80*F('.2892')*(high+pair)))
eg=F("1.79")
single=(1-1/(2*c)+eg+c/18)/2+(1+F(1,9)+c/96)/4
empty=(F(1,2)-1/(6*c*c)+2*eg)/8+(F(3,2)*eg-1)/24
parts=[empty,single,pair,high]
co=F(".2892")*80
print('component ceilings, total:',*[float(co*v) for v in parts],float(co*sum(parts)))
assert co*sum(parts)<137
def shape():
    # Integer analogue Delta h_+^2 integrated exactly on a common grid by Simpson.
    checks=0
    for r in range(3,8):
        for zs in combinations(range(1,10),r):
            signs=[(0,1)]
            for z in zs: signs+=[(s+z,-e) for s,e in signs]
            def diff(x):return sum(e*max(0,x-2*s)**2 for s,e in signs)
            assert diff(2*sum(zs)+1)==0
            assert all(diff(i)==(-1)**(r+1)*diff(2*sum(zs)-i) for i in range(2*sum(zs)+1))
            if r==3:
                assert min(diff(i) for i in range(2*sum(zs)+1))>=0
                assert sum(diff(2*i)+4*diff(2*i+1)+diff(2*i+2) for i in range(sum(zs)))==48*zs[0]*zs[1]*zs[2]
            checks+=1
    print('integral/symmetry finite identities',checks)
def sample(X=2**19):
    # Deliberately enlarged a=1/4 only for arithmetic checks.
    N=2*X+3
    lt=list(range(N))
    for p in range(2,int(N**.5)+1):
        if lt[p]==p:
            for k in range(p*p,N,p):
                if lt[k]==k:lt[k]=p
    for h in (-2,2):
        sums=defaultdict(float); rows=rep=high=0
        for n in range(X+1,2*X+1):
            if lt[n+h]!=n+h:continue
            s=[];big=[];m=n
            while m>1:
                p=lt[m]
                (s if p**4<=X else big).append(p)
                while m%p==0:m//=p
            if len(s)<2: continue
            rows+=1; rep+=any(n%(p*p)==0 for p in s); high+=len(s)>=3
            def ds(ps):
                ar=[(1,1)]
                for p in ps:ar+=[(p*d,-v) for d,v in ar]
                return ar
            t=log(n)
            lhs=sum(v*max(1-2*log(d)/t,0)**2 for d,v in ds(s+big))
            rhs=4/t**2*sum(w*sum(v*max(t/2-log(b)-log(d),0)**2 for d,v in ds(s)) for b,w in ds(big))
            assert abs(lhs-rhs)<1e-11
            sums[tuple(s)]+=rhs
        print('a=1/4 check, h, marks>=2, marks>=3, repeated, distinct patterns:',h,rows,high,rep,len(sums))
shape(); sample()
