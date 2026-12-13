"""Integer certificate for the 4/7 cut, no external packages."""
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
b=F(1,12)
cx=interval(a)[1]
bl,bh,_=interval(b)
mu=list(masses(2*b))
yl=sum(x[0] for x in mu)
yh=sum(x[1] for x in mu)
rho=sum(-x[0] if k%2 else x[1] for k,x in enumerate(mu))
U=2*yh+2*rho
V=2*yl-2*rho
du=U-bl
dv=bh-V+F(3269,1000)
L=F(233175,100000)
assert du>0 and dv>0 and rho>0
print('ca,cl,ch, yl,yh,rho5, U,V,du,dv',*[float(v) for v in (cx,bl,bh,yl,yh,rho,U,V,du,dv)])
def GH(th,N=210000):
    assert (N*th).denominator==1 and 5*(N//5)==N
    R=N-int(th*N)
    A=N//5
    assert N*2//5<=R and 2*R<N
    g=h=0
    # x=i/N..(i+1)/N, lower t=max(a,1-x-R/N)
    for i in range(A,R):
        t=max(A,N-i-R-1)
        if N-i>2*t:
            g+=ceil((logfi(N-i-t,t)+128)*N,3*i*(N-i-1))
    for i in range(N//2,N-R):
        h+=ceil((logfi(i+1-A,A)+128)*(logfi(N-i-A,A)+128)*N,
                i*(N-i-1)*S)
    return F(g,S),F(h,S)
for th in (F(4,7),F(58,100),F(3,5)):
    g,h=GH(th)
    z=L-du*(cx+2*g)-dv*2*h
    print(float(th),float(g),float(h),float(z))
    target={F(4,7):247,F(58,100):3527,F(3,5):13385}[th]
    assert z>F(target,10**5)
assert cx<F(18072864,10**7) and du<F(1000914,10**6) and dv<F(226991,10**5)

