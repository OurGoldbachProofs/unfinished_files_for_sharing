"""Integer certificate for the fixed raw shells, 3/5 levels, no external packages."""
from fractions import Fraction as F
assert __debug__
def ceil(a,b):
    return (a+b-1)//b
S=10**14
N=300000
def logfi(p,q):
    """floor-scale lower, atanh, 24 terms."""
    assert q<=p<=3*q
    a,b=p-q,p+q
    r=a*S//b
    v=0
    for i in range(1,48,2):
        v+=2*r//i
        r=r*a*a//(b*b)
    return v
assert F(2*S,49*2**49)*F(4,3)<1 # discarded tail bound
# At most 2 units in each of 24 powers, 1 for each term rounding.
def upper(stop,M=20000):
    assert (M*stop).denominator==1 and stop<=3
    return 4*(1+F(sum(ceil((logfi(M+i,M)+128)*M,2*M+i)
                 for i in range(1,int(M*(stop-1))+1)),S*M))

def masses(a):
    assert (a*N).denominator==1
    d=int(a*N)
    lo=[0]*d+[S*N//(i+1) for i in range(d,N)]
    hi=[0]*d+[ceil(S*N,i) for i in range(d,N)]
    yield F(1),F(1)
    for j in range(2,int(1/a)+1):
        l=h=0
        a=[0]*d;b=[0]*d
        for i in range(d,N):
            a.append(l//(i+1))
            l+=lo[i-d]; h+=hi[i-d]
            b.append(ceil(h,i))
        lo,hi=a,b
        yield F(l,S*N),F(h,S*N)

def interval(a):
    m=list(masses(a))[1:]
    return sum(x[0] for x in m),sum(x[1] for x in m),m[3][1] if len(m)>3 else F(0)

a=F(1,5)
b=F(1,10)
cx=interval(a)[1]
bl,bh,_=interval(b)
mu=list(masses(F(1,6)))
yl=sum(x[0] for x in mu)
yh=sum(x[1] for x in mu)
rho=sum(-x[0] if k%2 else x[1] for k,x in enumerate(mu))
U=(yh+rho)*F(5,3)
V=(yl-rho)*F(5,3)
du=U-bl
dv=bh-V+F(3269,1000)
L=F(233175,100000)
assert du>0 and dv>0 and rho>0
print('ca,cl,ch, yl,yh,rho5, U,V,du,dv',*[float(v) for v in (cx,bl,bh,yl,yh,rho,U,V,du,dv)])
Q=F(10,3)-F(6501144,10**8)
ll=interval(a)[0]*V-Q
uu=cx*U-L
sl=L-du*cx
print('lower,upper,range,margin',*[float(t) for t in (ll,uu,uu-ll,sl)])
assert ll>F('6.87750') and uu<F('7.81664')
assert uu-ll < F('.93914') and sl>F('.52312')
