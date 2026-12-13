"""Real contribution of length-two witnesses at the original shift. Integer grid."""
import numpy as np
from itertools import product
from fractions import Fraction as F
def scores(N=1000,urange=None):
    Q=10**11
    assert N==1000 and 8*Q*N < 2**60
    a=144*N//1000;b=272*N//1000;c=3*N//5
    # Keep only interior complete boxes, d endpoints in units 1/(10N).
    p,r=np.meshgrid(np.arange(80*N//1000,a,dtype=np.int64),
                    np.arange(58*N//1000,a,dtype=np.int64))
    rows=[]
    for q in range(a,b):
        T=10*c if q<N//5 else min(5*(N+q+1),10*N-15*q,25*N//4)
        use=(p>r)&(10*(q+p+3*r)>T)&(10*(q+p+3*r+5)<25*N//4)
        if use.any(): rows.append(np.array([p[use]*0+q,p[use],r[use]]))
    v=np.hstack(rows)
    q,p,r=v
    assert int(q.max())*int(p.max())*int(r.max())<2**62
    A=(q+1)*(p+1)*(r+1)
    prefix=q+p+3*r+5
    print('N, boxes',N,len(q))
    # precompile slots 1,2,3 sums (lower endpoints for 3 separately).
    bins=[]
    for I in product((1,2,3),repeat=3):
        x,y,z=[sum((v[i]+1 for i,k in enumerate(I) if k==j),0) for j in (1,2,3)]
        bins.append((x,y,z,z-I.count(3)))
    for u in (range(a,N//4) if urange is None else urange):
        d=np.zeros(len(q),dtype=np.int64)
        for x,y,z,w in bins:
            lo=u+w;hi=u+1+z
            # Different integer arrays or scalars. A positive margin in each slot.
            dd=np.minimum(10*(N-hi),4*N+6*lo)
            ok=(x<u)&(10*(hi+y)<dd)
            d=np.maximum(d,np.where(ok,dd,0))
        gain=d-10*prefix
        ok=gain>0
        # Cost at scale Q. s>2, s<4; G >= 4(D-2r)/D^2
        D=d[ok]-10*(q+p+r)[ok]
        assert (D<40*r[ok]).all()
        assert 40*N*Q*max(0,int(gain.max()))<2**62
        term=40*N*Q*gain[ok]//(D*D)//A[ok]
        if len(term):assert len(term)*int(term.max())<2**62
        yield u,int(term.sum()),int(ok.sum())
if __name__=='__main__':
    m=list(scores())
    print(min(m,key=lambda t:t[1]),max(m,key=lambda t:t[1]))
    assert min(t[1] for t in m)==108835149

