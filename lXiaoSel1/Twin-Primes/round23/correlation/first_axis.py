"""Adaptive replacement on either true semiprime in R22 combined."""
import numpy as np
from fractions import Fraction as F
old=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1213146298,17814833360,56609211884,103410305370,207236162624,497489555956,1115489246292,2209964531262,3592167764458,4431451326268,5204153224954,5439490737492,5771040605858,5621462708916,5436896862806,5233722506116,5050143988876,4850928807456,4576165547666,4199275906994,3620572099676,2849304008484,1722306011488,826077218714,361153332876,63672729134,2820013772,443352,0,0,0,0,0,0,0]
def profile(V):
    Q=10**9; R=10**12
    assert V in (6000,12000)
    i=np.arange(V//8,26*V//100,dtype=np.int64)
    U=i+1
    twice=np.maximum(6*V//5-2*U,np.minimum(V-U,2*V-5*U))
    c=np.minimum(130*i,20*twice)
    d0=np.maximum(6*V,np.minimum(5*V+5*U,10*V-15*i))
    D=np.arange(6*V,25*V//4+1,dtype=np.int64)[:,None]
    z=13*(D-10*i)
    assert np.all(z<=4*c) and np.all(z>=2*c) and np.all(z<=65*V)
    x=z-2*c
    h=Q*x//z
    total=0
    for j in range(22):
        total=total+2*h//(2*j+1)
        h=(h*x//z)*x//z
    assert 260*V*(2*Q+256)<2**63
    low=260*V*total//z
    high=(260*V*(total+256)+z-1)//z
    delta=np.maximum(0,low-high[d0-6*V,np.arange(len(i))])
    assert (delta<10*Q).all()
    return i,2*delta*(R//Q)//(i+1)
def calc(V):
    cols,score=profile(V)
    assert len(old)==52
    u=np.arange(V//3,2*V//5,dtype=np.int64)
    def level(m,h):
        return np.minimum(4*V+6*m,10*V-10*(m+h))
    static=level(u,1)
    accum=np.zeros(len(u),dtype=np.int64)
    for j in range(25,52):
        idx=np.flatnonzero(cols//(V//200)==j)
        i=cols[idx]
        J=static[:,None]
        J=np.maximum(J,6*V)
        assert J.max()<=25*V//4
        new=score[J-6*V,idx].sum(axis=1)
        assert new.max()<2*10**12
        change=np.maximum(new*1000-old[j],0)
        accum+=change
    assert accum.max()<10**15
    # denominator (u+1)*(V-u-1) upper bounds rescaled exponent u*(1-u)
    den=(u+1)*(V-u-1)
    total=sum(int(x)*V//int(y) for x,y in zip(accum,den))
    out=F(total,2*10**15)
    print("mesh",V,"raw",total,"gain",float(out))
    return out
if __name__=='__main__':
    assert __debug__
    assert calc(12000)==F(8632211916409,2*10**15)
