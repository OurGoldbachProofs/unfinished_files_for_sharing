"""Integer certificate for the R37 rough Chen rows, no external packages."""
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

for v,a,target in [('.25','.18','.2918'),('.25','.2','.2185'),('.25','.22','.0095'),('.26','.18','.0502'),('.261','.18','.0222')]:
    w=1-F(v)
    t=min(w/2,1-F(5,2)*F(v))
    a=F(a)
    x=t/(w*a)-1
    assert 1<x<3
    lo=F(logfi(x.numerator,x.denominator),S)
    m=sum(p[1] for p in list(masses(a))[2:])
    p=2*w/t*lo
    assert p-F(10,3)*m>F(target)
    print(v,float(a),*[float(x) for x in (t,m,p,p-F(10,3)*m,p-F('3.269')*m)])

