"""Integer certificate for the asymmetric rough shells, no external packages."""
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
for b in (F(1,10),F(1,8)):
    b0,b1,_=interval(b)
    U=upper(1/(2*b)-2)
    V=4*(1+interval(2*b)[0])-U
    assert V>0 and U>b1
    print('b, m(C_b), upper, lower:',*[float(t) for t in (b,b0,b1,U,V)])
    for a in (F(1,5),F(11,50),F(47,250)):
        a0,a1,m=interval(a)
        d=F(4,7) if a>=F(1,5) else F(1,2)
        z=d/a-1
        L=F(2,d)*F(logfi(z.numerator,z.denominator),S)
        cap=2/d
        debit=a1*(b0-U)+L-6*b1*m
        target=a1*U-L
        floor=a0*V-cap
        assert V<b1+1
        print('a,c_a,L,cap, m5 upper, S, raw target, CC-PP, deficit',
              *[float(t) for t in (a,a0,a1,L,cap,m,debit,target,floor,target-floor)])

