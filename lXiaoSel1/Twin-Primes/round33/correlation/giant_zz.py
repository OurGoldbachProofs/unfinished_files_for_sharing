"""R33: directed ZZ single-mark cut and giant exclusion, using Fraction."""
from fractions import Fraction as F
from math import factorial
assert __debug__
def expup(x):
    assert 0<=x<=22
    return sum(x**i/factorial(i) for i in range(81))+x**81/factorial(81)/(1-x/82)
def explow(x):
    return sum(x**i/factorial(i) for i in range(10))
def tail(x,n):
    assert 0<x<n+1
    return x**n/factorial(n)/(1-x/(n+1))
assert explow(F(1))>F('2.7')
assert explow(F('.7'))>2
for lo,g in [('.144','.54'),('.416','.16'),('.372','.23'),('.448','.10')]:
    assert explow(F(g))>2*(1-F(lo))
def calc(s,r,T,cap,ell1,ell2,M=6):
    # Local presieve factors and relative cost.
    s=F(s)
    ell1,ell2=F(ell1),F(ell2)
    R=F('.7')**(r+1)/factorial(r+1)
    d=2*R/(1-F('.7')**2/((r+2)*(r+3)))
    assert d/(1-d)<F('2.1')*R
    low=(8*F('.276') if s==F('.003') else 16)*F('2.1')*R/s**2
    # Left sums: e^(-Tk/N) <= (N/(N+T))^k. Round upwards each time.
    Q=10**20
    N=100000
    assert (s*N).denominator==1
    v=Q; sums=[0,0,0,0]
    for k in range(N):
        if k>=int(N*s):sums[0]+=(v+k-1)//k
        if k>=N//80:sums[1]+=(v+k-1)//k
        if k>=N//50:sums[2]+=(v+k-1)//k
        if k>=46*N//1000:sums[3]+=(v+k-1)//k
        v=(v*N+N+T-1)//(N+T)
    assert F(sums[0],Q)<ell1 and F(sums[1],Q)<ell2
    assert F(sums[2],Q)<F('.703') and F(sums[3],Q)<F('.252')
    P=F('1.724')*expup(F(T,2))
    q=expup(T*(1-F('.372')))
    r4=expup(T*(1-F('.448')))
    A=P*tail(ell1,cap-2)
    B=F(4,3)*F('.131')*max(q*tail(ell1+F('.703'),cap-2),r4*tail(ell1+F('.703'),cap-4),
        expup(T*(1-F('.552')))*tail(ell1+ell2,cap-4))
    C=F('1.724')*max(expup(T*(1-F('.144')))*tail(ell1+F('.54'),cap),
                     expup(T*(1-F('.416')))*tail(ell1+F('.16'),cap-1))
    D=F('.131')*max(q*tail(ell1+F('.252')+F('.23'),cap-2),r4*tail(ell1+F('.252')+F('.1'),cap-4))
    high=M*(A+B+C+D)/(F('2.7')*T*s)
    print(str(s),cap,T,'J upper',*[v/Q for v in sums], 'cost low,high,total', *[float(x) for x in (low,high,low+high)])
    return low+high
assert F('.42')+26*F('.003')<F('.499')
assert F('.49')+38*F('.0002')<F('.499')
r25=calc('.003',10,20,25,'2.30','1.05')
r40=calc('.0002',16,20,40,'4.98','1.05')
r33=calc('.003',10,20,33,'2.30','1.05',20_000_000)
assert r25<F('.000412') and r40<F('.000000056') and r33<F('.000293')
assert F('.144')+F('.272')==F('.416')
assert 1-F('1.5')*F('.272')==F('.592')
assert F('.592')-2*F('.020')==F('.552')
assert F('.592')-2*F('.046')==F('.50')
for eps,b in [(r25,'.3255'),(r40,'.3259'),(r33,'.3256')]:
    joint=F('1.9508')**2-eps-F('3.6099879500324')+F('.13035')
    assert joint>F(b)
    print('joint constant',float(joint))
