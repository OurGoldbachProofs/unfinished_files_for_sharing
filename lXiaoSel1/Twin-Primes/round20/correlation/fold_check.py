"""R20: certified folded upper on a specified two-prime axis, based on R16. Run with assertions."""
from fractions import Fraction as F
import numpy as np
# Return lower integer slope profile in thousandths.
def profile(upper):
    def logup(x):
        z=(x-1)/(x+1)
        assert 0<=z<=F(1,2)
        return 2*sum(z**(2*j+1)/(2*j+1) for j in range(21))+2*z**43/(43*(1-z*z))
    def slope(i):
        s=F(i,10)
        r=1-s/(s-1)*logup(s-2) if upper else s/(s-1)-logup(s-1)
        return int(r*1000)
    a=30 if upper else 21
    c=[slope(i) for i in range(a,41)]+[0]
    return [(i,c[i-a]-c[i+1-a]) for i in range(a,41)]
def run(R,cap):
    """R grid denominator. cap an upper bound for d0 in units .001."""
    assert R%1000==0 and 1000<=R<=5000 and 600<=cap<=625
    Q=10**12
    Uc=profile(True); Lc=profile(False)
    def lo(t,T):return np.minimum(R+t,2*R-3*T)
    def hi(t,T):return np.minimum(5*R//4,np.minimum(R+T,2*R-3*t))
    def calc(level,better,s,z,den,cs,ok,real=None):
        sel=ok & (better>level) & (level<2*s+8*z)
        if not sel.any():return 0,0
        B=(level-2*s)[sel]; D=(better-2*s)[sel]
        Z=z[sel]; W=den[sel]
        assert (B>=R//10).all() and (D>B).all() and (W>0).all()
        assert 20*R*Q<2**60 and 81000*Q<2**60
        gain=0
        for i,c in cs:
            M=np.minimum(5*D,i*Z)
            gain+=c*np.maximum(4*R*Q//B-(20*R*Q+M-1)//M,0)
        amount=gain//W
        assert len(W)*int(amount.max())<2**62
        return int(amount.sum()),0 if real is None else int(amount[real[sel]].sum())
    # Keep only p<.2, so every first prime passes for all base exponents
    # after taking one-sided compact subsets and removing slack.
    A=R//5
    old=2*R*cap//1000
    q1=np.arange(R//20,A,dtype=np.int64)
    q,r=np.meshgrid(np.arange(R//30,A,dtype=np.int64),np.arange(R//30,A,dtype=np.int64))
    ok=r+1<q
    q=q[ok];r=r[ok];V=q+1;W=r+1;qr=lo(q+r,V+W)
    first=second=extra=0
    for p in range(R//15,A):
        U=p+1
        z=p+q1
        a,_=calc(np.full_like(z,old),lo(z,z+2),z,q1,U*(q1+1),Uc,q1+1<p)
        first+=a
        z=p+q+r
        d1=np.maximum(old,hi(p+q,U+V))
        floor=np.maximum(d1,2*(U+V+3*W))
        pr=lo(p+r,U+W)
        d2=np.maximum(np.where(2*(U+W+2*V)<pr,pr,0),np.where(2*(V+W+2*U)<qr,qr,0))
        d2=np.maximum(d2,lo(z,z+3))
        a,e=calc(floor,d2,z,r,U*V*W,Lc,V<p,2*(p+q+3*r)>d1)
        second+=a
        extra+=e
    scale=1000*Q
    print('grid',R,'cap',cap,'scores',first,second,'of which new triples',extra,
          'total',first+second,'/',scale,'diagnostic',(first+second)/scale)
    return F(first+second,scale),F(extra,scale)
def logs(x):
    t=(x-1)/(x+1)
    assert 0<=t<1
    p=2*sum(t**(2*j+1)/(2*j+1) for j in range(36))
    return p,p+2*t**73/(73*(1-t*t))
if __name__=='__main__':
    assert __debug__
    gain,real=run(3000,600)
    assert gain>F('.05556396') and real>F('.00410414')
    # low (.265,1/3], high (.4,.44], balanced (.44,.5]
    ml=logs(F(147,106))
    mh=logs(F(33,28))
    qt=logs(F(14,11))
    m=tuple(ml[i]+mh[i] for i in [0,1])
    assert gain*m[0]>F('.027298')
    # Primitive on (1/3,3/8] and (3/8,2/5].
    mid=(5*logs(F(9,8))[1]+2*logs(F(16,15))[1]-3*logs(F(25,24))[0]
         +2*logs(F(10,9))[1]+F(2,15))
    old=m[1]*F(10,3)+mid
    assert old<F('2.577236')
    new=old-gain*m[0]
    assert new<F('2.54994')
    cap=F(10,3)-gain
    paid=cap*qt[1]
    assert paid<F('.790474')
    K=F('.63528496')  # round19/lead/balance_check.py
    gate=K-(1-F('.26346'))*(cap-1)*qt[1]
    assert gate>F('.23069')
    assert real*qt[0]/36>F('.00002749')
    for key,value in [('base_core',old),('save_core',gain*m[0]),
       ('new_core',new),('paid_balance',paid),('gate',gate),
       ('rows_balance',real*qt[0]/36)]:
        print(key,float(value))
