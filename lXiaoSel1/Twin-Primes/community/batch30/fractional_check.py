"""Batch30: one positive second-place swap in the reverse .163-.206 cap.
No analytic claims are checked by the grid. LD13, LD30 and R95a are prior inputs.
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
from slice_check import mass,log

def grid(R=3000,start=169):
    assert R in (1000,2000,3000,4000)
    # Integers i,j,k for lower x,v,w. h = j+k. All level letters in units 1/(2R).
    u=np.arange(R//40,14*R//100,dtype=np.int64)
    j,k=np.meshgrid(u,u)
    ok=j>k
    j,k=j[ok],k[ok]
    h=j+k
    P=np.minimum(R+h,2*R-3*(h+2))
    fee=count=0
    for i in range(start*R//1000,206*R//1000):
        P0=np.where((P>2*(h+2)+4*(i+1))&(3*P>6*(h+2)+2*R),P,0)
        T=np.minimum(R+i+k,2*R-3*(i+k+2))
        P0=np.maximum(P0,np.where((T>2*(i+k+2)+4*(j+1))&(3*T>6*(i+k+2)+2*R),T,0))
        active=(6*(j+1)<R-i-1)&(P0>R+i+1)
        B=R-i-2*h[active]                       # upper bound for old level
        E=P0[active]-2*(i+h[active]+3)           # lower bound for available new level
        V=np.minimum(E,6*k[active])
        assert (B>=R//4).all() and (E>=R//4).all() and (V>0).all()
        paid=4*R*10**9*np.maximum(0,V-B)//(B*V)
        assert (paid<=16*10**9).all()
        term=paid*10**7//((j[active]+1)*(k[active]+1))
        assert len(term)<250000 and (term<=26*10**13).all()
        # Common bound: (140R/1000)^2 * 16e16/(R/40)^2 < 5.02e18
        fee+=4*71*(R-i-1)*int(term.sum())
        count+=int((paid>0).sum())
    return count,F(fee,125*R**2*10**16)
def show(label,*vals):
    print(label,*('%.14f'%v for v in vals))


b,w,K=F('.206'),F('.568'),F('3.243310')
c=w/(2+w)
assert c==F(71,321) and b<c
B=mass(b)
assert 1/(1-2*b)<(2-w)/w<(1-2*b)/b
def primitive(x,up):
    return x*log(2/(2-w),up)+(1-2*x)*(1+log(1/(1-2*x),up))/2-(1-x)*(1+log(1/(1-x),not up))
def base(a,A,up):
    return (K*(A[int(up)]-B[int(not up)])+
            4*w*(b-a)*(4-K*log((2-w)/w,not up))-
            8*K*(primitive(b,not up)-primitive(a,up)))
def at(y,n):
    x=F(1,y)
    v=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
    z=v+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(v,z),max(v,z)
t,T=at(5,32)
v,V=at(239,12)
pi,P=16*t-4*V,16*T-4*v
# Same W as R95a; the .83 multiplier is a lower bound for the old shadow.
oldcount,h=grid(start=182)
o=F('.182')
r=4/K-1
assert 1-b/(2*(1-b))-(1-o)*r*r/(8*o)>F('.83')
extra=h*F('.83')/w
print("old cells",oldcount)
show("old correction",h,extra)
assert oldcount==483613 and extra>F('.0024687369')
for tag,rate,floor in (("either",F('.669291785'),F('2.77960558')),("minus",F('.669014752'),F('2.77988261'))):
    val=F('3.82100113')-rate-F('.374572497')+extra
    show(tag+" W=W_diamond bound, W* bound", val,val-F('.028151448'))
    assert val>floor and val-F('.028151448')>floor-F('.028151448')

for i,lo,tol,n,lower in [(169,'3.79095','.414884612',1109840,'.0053444799'),(163,'3.82100113','.481182771',1411190,'.0075581545')]:
    a=F(i,1000)
    A=mass(a)
    J=base(a,A,False),base(a,A,True)
    count,g=grid(start=i)
    bill=J[1]-g
    print("start",i,"cells",count)
    show("baseline",*J)
    show("gain",g)
    show("bill at most",bill)
    assert count==n and g>F(lower) and bill<F(tol)
    ordinary=2+4*log(2)-P*P/6-A[1]-4*w*(c-a),2+4*log(2,True)-pi*pi/6-A[0]-4*w*(c-a)
    show("ordinary",*ordinary)
    for tag,rate in (("either",F('.697443233')),("minus",F('.697166200'))):
        floors=F(lo)-rate
        show(tag+" before / after / excess",floors-J[1],floors-bill,floors-bill-ordinary[1])
        assert floors-J[0]<ordinary[0]<ordinary[1]<floors-F(tol)-F('.001')
