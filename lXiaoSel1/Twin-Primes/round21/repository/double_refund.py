"""Directed lower on joint two-label rebates via a true least prime. Requires NumPy."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
@lru_cache(None)
def loglo(x):
    if x<=1:return F(0)
    t=(x-1)/(x+1)
    return 2*sum(t**(2*j+1)/(2*j+1) for j in range(15))
def meas(i,R,a):
    # x in [i/R,(i+1)/R], least h prime; all companions above max(x,a).
    t=F(i,R); T=F(i+1,R); s=1-t; low=1-T; z=max(T,a)
    m2=1/s if T<=F('.265') else 0
    m3=loglo((low-z)/z)/s
    m4=max(0,low-3*z)**2/(12*(s/3)**3)
    return (m2+m3+m4)/(i+1)
def certify(R,sliding):
    assert R%1000==0 and 1000<=R<=20000 and __debug__
    # lower p and higher q (index cells), open comparisons made strict
    p,q=np.meshgrid(np.arange(117*R//1000,157*R//1000,dtype=np.int64),
                    np.arange(130*R//1000, R//4,dtype=np.int64))
    P=p+1;Q=q+1
    if sliding:
        # q>1/7, rho(q)=5/16 * max(.6-q,(1-q)/2)
        ok=(7*q>R)&(32*p>5*np.maximum(6*R//5-2*q,R-q))
    else:
        ok=(p>=132*R//1000)&(Q<=245*R//1000)
    ok&=(P<q)&(8*(3*P+Q)<5*R)
    p=p[ok];q=q[ok];P=p+1;Q=q+1
    # exponents in units 1/(10R)
    def Rlo(x,w=1):return np.minimum(10*(R-x-w),4*R+6*x)
    def thlo(x,w=1):return np.minimum(5*R+5*x,10*R-15*(x+w))
    def route(d,ok):return np.where(ok,d,0)
    theta=thlo(p+q,2); th=thlo(q)
    scale=10**12
    total=[F(0)]*4
    for i in range((154 if sliding else 200)*R//1000,R//3):
        I=i+1
        c1=Rlo(i+p,2);c2=Rlo(i+q,2)
        d=np.maximum(route(c1,(Q<i)&(c1>10*(I+P))),route(c2,(P<i)&(c2>10*(I+Q))))
        d=np.maximum(d,route(Rlo(i),P+Q<i))
        d=np.maximum(d,route(theta,theta>10*(I+P+Q)))
        d=np.maximum(d,route(th,th>10*(I+Q)))
        keep=d>10*(3*P+Q)
        if not keep.any():continue
        D=(d-10*(P+Q))[keep]; x=P[keep]; y=Q[keep]
        assert (D>20*x).all() and (D<40*x).all()
        A=D-20*x
        z=scale*A//D
        series=z.copy()
        for j in (3,5,7,9):
            z=(z*A//D)*A//D
            series+=z//j
        assert 40*R*scale<2**61 and int(series.max())<scale
        score=(40*R*series//D)//(x*y)
        assert len(score)*int(score.max())<2**61
        g=F(int(score.sum()),scale)
        if sliding:
            price=F(1,2) if I<=260*R//1000 else F(1)
            mass=meas(i,R,F('.260'))
            j=0 if I<=200*R//1000 else 1 if I<=260*R//1000 else 2 if I<=265*R//1000 else 3
        else:
            price=F(1)
            mass=meas(i,R,F('.2'))
            j=1 if I<=260*R//1000 else 2 if I<=265*R//1000 else 3
        total[j]+=price*mass*g
    print('mode',sliding,'grid',R,'subtotals',list(map(float,total)),'total',float(sum(total)))
    return sum(total)
if __name__=='__main__':
    v=certify(6000,True)
    f=certify(6000,False)
    assert v>F('.02370458') and f>F('.03579015')
    print('sliding Q with original J debit',float((F('6.060770')-v-F('.00027510'))/2))

