"""Batch30: lower sieve at a zero endpoint with a positive replacement."""
from fractions import Fraction as F
from math import factorial
import numpy as np
assert __debug__
def grid(R=120000,step=60,delta=30,limit=1200):
    # units 1/R; delta/R is width above the rough cutoff w.
    assert (R,step,delta,limit)==(120000,60,30,1200)
    assert F('3.243310')*F('.57')<F('1.85')
    assert sum(F('.57')**k/factorial(k) for k in range(12))>1/F('.57')
    assert F(2*10**6,19*2**19)*F(4,3)<1
    idx=np.arange(R//40,10*R//100,step,dtype=np.int64)
    u,v=np.meshgrid(idx,idx);mask=u>v
    u=u[mask];v=v[mask];U=u+step;V=v+step
    Q=10**6
    def lg(b,e):
        # b>=2e; log((b-e)/e), b<=4e. Q times lower bound.
        a=b-2*e
        assert (b>=2*e).all() and (b<=4*e).all()
        z=(a*Q)//b
        ans=0
        for j in range(1,18,2):
            ans+=2*z//j
            z=(z*a*a)//(b*b)
        return ans
    def offer(m,M,e,f):
        P=np.minimum(R+m,2*R-3*M) # units 1/(2R)
        S=P-2*M
        return np.where((3*S>2*R)&(S>4*e)&(S>2*e+4*f),P,0)
    saved=saved2=pos=paid=inc=0;cases=0
    rows=0
    for t in range(15*R//100,206*R//1000,step):
        T=t+step
        w=(R-T)//6; hi=(R-t)//6
        assert 6*w==R-T and 6*hi==R-t
        for Eps in range(delta,limit+1,delta):
            lo=w+Eps-delta; r=hi+Eps
            if 7*r>=R: continue
            P=np.maximum(offer(t+u,T+U,r,V),offer(t+v,T+V,r,U))
            P=np.maximum(P,offer(lo+u,r+U,T,V))
            P=np.maximum(P,offer(lo+v,r+V,T,U))
            P=np.maximum(P,offer(u+v,U+V,T,r))
            B=2*hi-(Eps-delta)-u-v
            E=np.minimum(P//2-T-r-U-V,4*v)
            mask=(2*U<2*w-Eps)&(B<4*v)&(E>2*V)
            b=np.maximum(B[mask],2*v[mask]);e=E[mask]
            g=(2*R*lg(e,V[mask])//e)-(2*R*(lg(b,v[mask])+100)//b+1)
            cases+=int((g>0).sum())
            # In units 1e-10 after multiplying each cell by du*dv/(uv)
            assert len(g)<=50000 and (g<50*Q).all()
            cost=(np.maximum(g,0)*10**4*step**2)//(U[mask]*V[mask])
            gain=F(int(cost.sum()),10**10)
            loss=F(37*R,10*(2*w-Eps))*F(3*Eps,2*w-Eps)
            s=max(0,gain-loss)*F(step*delta,r*R*R)
            saved+=4*t*s
            inc+=s*F(R*R,T)
            if t>=163*R//1000: saved2+=4*F('.568')*(R-T)*s
            pos+=int(gain>loss)
            if gain>loss:paid+=int((g>0).sum())
            rows+=1
    print('rows',rows,'positive',pos,'cases',cases,'paid',paid)
    print('witness mass, main/old saving',float(inc),float(saved),float(saved2))
    assert (rows,pos,cases,paid)==(2554,1236,12010510,6154100)
    assert inc>F('.00176003') and saved>F('.00020942') and saved2>F('.00041226')
    return inc,saved,saved2

inc,credit,old=grid()
for row,c in [(('2.54720094','2.54791827'),credit),
              (('2.67198612','2.67226315'),old),
              (('2.484887','2.485604'),credit)]:
    print('add once',*(float(F(x)+c) for x in row))
