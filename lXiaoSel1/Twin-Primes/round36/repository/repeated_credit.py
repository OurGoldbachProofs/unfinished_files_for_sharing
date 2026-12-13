"""R36: fixed-bin true extra-mark payment. Python 3; only integer/rational decisions."""
from fractions import Fraction as F
assert __debug__
Q=10**14
N=600000                     # integration in tagged x
M=120000                     # scaled rough-density grid
R=24000                      # paired prime labels
B=6000                       # band endpoint denominator
assert N%B==0 and R%B==0
def ceil(a,b):
    return (a+b-1)//b

# T(u)=u omega(u) above, and E(u)=sum_{j even} u f_j(u) below.
# Only need E through u=6, where only j=2,4 can contribute.
T=[Q]*(2*M+1)
for i in range(2*M,9*M):
    T.append(T[i]+ceil(T[i+1-M],i-M))
E=[0]*(6*M+1)
A=[Q]*(6*M+1)                 # T1 on [1,6]
for k in range(2,5):
    P=[0]*(k*M+1)
    for i in range(k*M,6*M):
        P.append(P[i]+A[i-M]//(i+1-M))
    if k%2==0:
        E=[x+y for x,y in zip(E,P)]
    A=P
def L(a):
    assert 600<=a<=800
    return F(10,3)*F(E[(3*M*B)//(5*a)],Q)
def mtag(a,b):
    x=a*(N//B)
    return F(sum(ceil(N*T[ceil((N-i)*M,x)],i*(N-i-1))
                 for i in range(x,b*(N//B))),Q)
def sd(d):
    z=1-2*F(d,B)
    assert 0<=z<=F(1,4)
    return 2*sum(z**j/j for j in range(1,32,2))+2*z**33/(33*(1-z*z))

def paid(a,b):
    tot=0
    assert a>=680
    for i in range(a*(R//B),min(960,b)*(R//B)):
        I=i+1
        for j in range(I+1,min(960,b)*(R//B)):
            J=j+1
            # lengths in units 1/(2R), choose a single route per cell
            d=R+j
            if 7*(I+J)<2*R:
                d=max(d,min(R+i+j,2*R-3*(I+J)))
            r=d-2*(I+J)
            if r<=4*I:continue
            assert 5*R//4-2*i-2*j<8*i
            # log(r/(2I)-1) = 2 atanh((r-4I)/r) from below
            w=(r-4*I)*Q//r
            t=w
            for l in range(3,14,2):
                w=w*(r-4*I)**2//(r*r)
                t+=w//l
            tot+=(8*R*t)//(r*I*J)
    return F(tot,Q)
u=F('1.00075')               # R35 same, b=.10
kap=F('3.268322')              # R20, extended to [.4,.5]
assert kap>F(10,3)-F('.06501144')
def run(cuts,d,bound):
    seq=cuts+[d]
    assert 2400<=d<=3000 and cuts[-1]<=2000 and 2*cuts[-1]+d>=B
    assert all(x<y for x,y in zip(seq,seq[1:]))
    m=sum(mtag(a,b) for a,b in zip(seq,seq[1:]))
    gain=sum(paid(a,b) for a,b in zip(seq,seq[1:]) if a<960)
    base=L(cuts[0])-u*m-kap*sd(d)
    print('k,d,L,m,unpaid lower,credit,final lower',len(cuts),d/B,
          *[float(z) for z in (L(cuts[0]),m,base,gain,base+gain)])
    assert base+gain>F(bound)
run([800,960,1164,1438,1855],2544,'0.00015')
run([800,933,1092,1295,1561,1888],2514,'0.00604')
run([758,866,954,1056,1176,1316,1484,1699,1924],2460,'0.00515')
run([716,826,890,959,1036,1123,1221,1332,1460,1616,1778,1944],2433,'0.0038')
run([682,770,823,863,901,942,986,1033,1083,1137,1195,1258,1326,1400,1482,1575,1670,1768,1867,1967],2400,'0.00137')

# Last section: elementary directed certificate for the number of bands.
def loglo(x):
    z=(x-1)/(x+1)
    return 2*sum(z**i/i for i in range(1,32,2))
assert 1+loglo(F(4,3))>F(55,100)*F(7,3)
assert 1+loglo(F(2))+F(1,6)>F(55,100)*F(10,3)
assert F('.55')-F(4,5)*sd(2400)>F('.225')
from math import isqrt
def root(x,u=0):
    n=x.numerator*Q**2//x.denominator
    return F(isqrt(n)+u,Q)
v=(root(F(15,2))-root(F(7),1))*root(F('.45'))
v+=(root(F(7))-root(F(5),1))*root(F('1.1'))+root(F(5))-root(F(3),1)
assert v*v>F('.9919') and v*v>12*(1-(kap-1)*loglo(F(3,2)))
print('squared lower integral',float(v*v))

