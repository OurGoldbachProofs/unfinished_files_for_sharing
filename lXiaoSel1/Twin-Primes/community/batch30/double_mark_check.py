"""Batch30: one positive second-place swap in the reverse (1/7)-.206 cap.
No analytic claims are checked by the grid. LD13, LD31 and R95a are prior inputs.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
assert __debug__
root=Path(__file__).resolve().parents[2]
for p,head in [('round84/lead/threshold.py','1b01f89ebd'),('round90/long-divisors/slice_check.py','6b978e146f')]:
    assert sha256((root/p).read_bytes()).hexdigest().startswith(head)
sys.path.insert(0,str(root/'round90/long-divisors'))
from slice_check import mass,log,m3

def grid(R=3500):
    assert R==3500
    # Integers i,j,k for lower x,v,w. h = j+k. All level letters in units 1/(2R).
    u=np.arange((R+39)//40,14*R//100,dtype=np.int64)
    j,k=np.meshgrid(u,u)
    ok=j>k
    j,k=j[ok],k[ok]
    h=j+k
    P=np.minimum(R+h,2*R-3*(h+2))
    fee=count=0
    for i in range(R//7,206*R//1000):
        P0=np.where((P>2*(h+2)+4*(i+1))&(3*P>6*(h+2)+2*R),P,0)
        T=np.minimum(R+i+k,2*R-3*(i+k+2))
        P0=np.maximum(P0,np.where((T>2*(i+k+2)+4*(j+1))&(3*T>6*(i+k+2)+2*R),T,0))
        active=(6*(j+1)<R-i-1)&(P0>R+i+1)
        B=R-i-2*h[active]                       # old upper level
        E=P0[active]-2*(i+h[active]+3)           # new lower level
        V=np.minimum(E,6*k[active])
        assert (B>=R//4).all() and (E>=R//4).all() and (V>0).all()
        paid=4*R*10**9*np.maximum(0,V-B)//(B*V)
        assert (paid<=16*10**9).all()
        term=paid*10**7//((j[active]+1)*(k[active]+1))
        assert len(term)<250000 and (term<=26*10**13).all()
        # Sharper common bound: (140R/1000)^2 * 16e16/(R/40)^2 < 5.02e18
        fee+=4*i*int(term.sum())
        count+=int((paid>0).sum())
    return count,F(fee,R**2*10**16)

def lglo(a,b,Q):
    # Q times the lower atanh series, only positive terms.
    assert a>=b>0
    c=a-b; d=a+b
    w=c*Q//d; val=0
    for j in range(1,32,2):
        val+=2*w//j
        w=w*c*c//(d*d)
    return val

def cap(N=3500,Q=10**17):
    R=7*N
    def ell(i):return min(400*i*i,26*R*R)
    def ceil(x,y):return -(-x//y)
    box=off=upl=low=bill=0
    for i in range(N,2*N):
        A=ell(i); c=i+1
        lo=A*Q//(100*R*c*(R-c))
        hi=ceil(ell(c)*Q,100*R*i*(R-i))
        low+=lo;upl+=hi
        bill+=max(4*hi,ceil(4*(R-c)*hi,2*R-5*c))
        off+=lo*lglo(R-c-2*N,2*N,Q)//Q
        for j in range(i,2*N):
            D=800*i*j-200*max(0,2*(i+j)-R)**2
            Lij=min(D,A+ell(j))
            box+=(2-int(i==j))*(Lij*Q//(100*R*c*(j+1)*(R-i-j)))
    return [F(x,Q) for x in (low,upl,bill,off)]+[F(box,2*Q)]
def at(y,n):
    x=F(1,y)
    v=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
    z=v+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(v,z),max(v,z)
def show(label,*vals):
    print(label,*('%.14f'%v for v in vals))

t,T=at(5,32)
v,V=at(239,12)
pi,P=16*t-4*V,16*T-4*v
Mlo,Mhi=mass(F(1,7))
K=F('3.24331')
lo,hi,bill,off,box=cap()
n,g=grid()
cap0=bill+K*(Mhi-off-box)
total=F('3.85059995')
ordinary=2+4*log(2)-P*P/6-Mhi-hi,2+4*log(2,True)-pi*pi/6-Mlo-lo
show('M',Mlo,Mhi)
show('semiprime weight',lo,hi)
show('bill/off/box',bill,off,box)
print('positive cells',n)
show('G',g)
show('cap / threshold / diagnostic margin',cap0-g,total-cap0+g,total-cap0+g-ordinary[1])
show('ordinary',*ordinary)
show('odd-zero stress',4-2*hi,4-2*lo)
a0,al,l,u=map(F,('.163','.568','.238','.25'))
eta=4*a0*(l+u-al*(1-a0))*(u-l)/(u*(1-u))
gain=(F('3.14')*log((1-u-a0)/a0)-4)*eta
show('old-test fixed correction',eta,gain)

source=F(30,49)*(K*m3(F(2,7))[0]-F('0.15'))
show('minus only: source / improved threshold',source,total-cap0+g+source)
assert n==3849705 and g>F('.0055997651')
assert bill<F('.632687647') and off>F('.082432314') and box>F('.141845782')
assert Mhi<F('.432803068') and cap0-g<F('1.303399003')
assert total-cap0+g>F('2.54720094') and source>F('.0007173255')
assert total-cap0+g+source>F('2.54791827')
assert F('2.5419923')<ordinary[0]<ordinary[1]<F('2.5420601')
assert 4-2*hi>F('3.69428')
assert 8*F(71,321)**2>8*a0*(2*u-al*(1-a0))
assert 2*l>al*(1-a0)
assert gain>F('.00001218')
for z in (F('2.64237512'),F('2.64265215')):
    show('old threshold improved',z+total-F('3.82100113')+F('.00001218'))
