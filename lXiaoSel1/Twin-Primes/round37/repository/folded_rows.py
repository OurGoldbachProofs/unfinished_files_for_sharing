"""Directed lower certificates for folded rows. Standard Python 3 only."""
from fractions import Fraction as F
assert __debug__
N,Q=600000,10**14
K=F('3.268322')
def ceil(a,b):
    return (a+b-1)//b

def tail(s):
    """Q-scaled upper sums for x f_j(x), at x=1."""
    assert (s*N).denominator==1
    a=int(s*N)
    prev=[Q]*(N+1)
    m=0
    for k in range(2,int(1/s)+1):
        cur=[0]*(k*a+1)
        for i in range(k*a,N):
            cur.append(cur[-1]+ceil(prev[i+1-a],i-a))
        assert len(cur)==N+1
        if k>=3:
            m+=cur[-1]
        prev=cur
    return F(m,Q)

def lower(v,s):
    w=1-v
    t=min(w/2,1-F(5,2)*v)
    r=t/(w*s)
    assert 2<r<=3 and t>F(1,3)
    q=(r-2)/r
    return 4*w/t*sum(q**j/j for j in range(1,50,2))

rows=[
    ('.17',[('.2635','.0111'),('.2638','.0031'),('.2639','.00040')]),
    ('.18',[('.25','.3310'),('.261','.0614')]),
    ('.20',[('.25','.2459')]),
    ('.22',[('.25','.0281')]),
]
if __name__=='__main__':
    for a,vs in rows:
        s=F(a)
        m=tail(s)
        for b,target in vs:
            lo=lower(F(b),s)
            net=lo-K*m
            assert net>F(target)
            print(b,a,float(m),float(lo),float(net))

