"""R95b. One rough ticket, exact radial excess and signed stress tests.
All claims use integers/fractions. External prices are paper inputs.
"""
from fractions import Fraction as F
from math import comb,isqrt
from pathlib import Path
from hashlib import sha256
import sys
assert __debug__
base=Path(__file__).resolve().parents[2]
td=base/'round84/lead'
assert sha256((td/'threshold.py').read_bytes()).hexdigest().startswith('1b01f89ebd')
sys.path.insert(0,str(td))
from threshold import layer,show,log
D=10**22
K=F('3.243310')
s=F('.12')
a,b=F('.182'),F('.206')
T=F('3.82100113')
# W upper/sufficient lower receipts: "both" price first; minus-only second.
T0=(F('2.77713684'),F('2.77741388'))
Wupper=F('2.746262020')
def sqrtlo(x):
    t=F(isqrt(x.numerator*D*D//x.denominator),D)
    assert t*t<=x<(t+1/F(D))**2
    return t

def atan(x):
    assert 0<x<=F(1,5)
    p=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(20))
    return p,p+x**41/41

def pi():
    A,B=atan(F(1,5))
    a,b=atan(F(1,239))
    return 16*B-4*a

def upper(N=75):
    # int_1^3 log t dt/(1+t) via r=(t-1)/(t+1)
    h=total=F(0)
    for k in range(1,N+1):
        if k&1:h+=F(1,k)
        total+=h/((k+1)*2**k)
    return F(10,3)*(1+total+F(1,2**N))

def pair(x):
    p=sqrtlo(1-x)
    l=max(a,(1-p-F(1,D))/2)
    r=max(a,(1-p)/2)
    if l>=b:return F(0)
    r=min(r,b)
    return 4*(b-l)-x*log(b*(1-r)/(r*(1-b)))

def triple(x,N=18):
    # M=4 pi/sqrt(3) int_{u0}^1 [u^2-3x/2]/(u^2+3) du
    v=sqrtlo(3*x/2)
    y=1-v
    assert 0<=y<F(1,7)
    t=F(0)
    for j in range(N+1):
        for i in range(j+1):
            k=j+i
            w=(1-v*v)/(k+1)-2*y/(k+2)+y*y/(k+3)
            t+=F(comb(j,i)*2**(j-i)*(-1)**i,4**(j+1))*y**(k+1)*w
    t+=y*F(1,4*8**(N+1))*F(8,7)
    return 4*pi()*t/sqrtlo(F(3))

def receipts():
    # Ordinary masses are diagnostics ONLY, not bounds on the shifted prime row.
    raw={k:layer(s,k) for k in range(3,9)}
    lo2=log((1-s)/s)
    mid=log((1-a)*b/(a*(1-b)),True)
    R0=lo2-mid+sum(raw[k][0] for k in raw)-layer(a,3)[1]
    R2=2*(lo2-mid+sum(raw[k][0] for k in (4,6,8)))
    R2hi=2*(log((1-s)/s,True)-log((1-a)*b/(a*(1-b)))+
            sum(raw[k][1] for k in (4,6,8)))
    G=upper()
    show('rough cap',G,True);show('ordinary R',R0);show('parity R',R2);show('parity R',R2hi,True)
    tests=(F('.5'),F('.6'),F('.64'),F(2,3))
    floors=tuple(map(F,("1.31704501",".98128221",".81810487",".69635305")))
    assert R0>F("2.98208757329535") and R2>F("4.37153201831114") and R2hi<F("4.37153201831631")
    assert G<F("4.68697211165008")
    stress=[]; uppermiss=[]
    for z,floor in zip(tests,floors):
        p=pair(z);q=triple(z) if z<F(2,3) else F(0)
        A=z*G+K*(p+q)
        B=T-A
        assert floor<B<floor+F(1,10**8)
        if z==F('.5'):assert floor-Wupper+z*R0>F('.06182677')
        if z==F('.6'):assert floor-Wupper+z*R0>F('.02427273')
        stress.append(F('3.808')-z*R2hi-floor)
        uppermiss.append(F('3.808')-z*R2-floor)
        print('lambda',z)
        show('  pair excess',p,True)
        show('  triple excess',q,True)
        show('  rough bill',A,True)
        show('  test floor',B)
        show('  ordinary W-lambda R',Wupper-z*R0,True)
        show('  model slack',B-Wupper+z*R0)
        show('  parity W-lambda R',F('3.808')-z*R2,True)
        show('  parity miss (rounded price)',uppermiss[-1],True)
        show('  both trigger fee',T0[0]-floor,True)
        show('  minus trigger fee',T0[1]-floor,True)
        show('  parity corrected W (minus)',F('3.808')-z*R2+T0[1]-floor,True)

    assert min(stress)>F('.19211463') and min(uppermiss)<F('.19211464')
    assert min(stress)==stress[2] and min(uppermiss)==uppermiss[2]
    assert T0[1]+min(uppermiss)<F('2.96952852')
    assert F('3.808')-8*F('.568')*(F(71,321)-b)>3
    show('minimal parity miss among four',min(stress))
    show('minimal parity miss among four',min(uppermiss),True)

if __name__=='__main__':receipts()

