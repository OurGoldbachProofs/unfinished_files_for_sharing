"""R97y. Directed constant and exact finite support tests. Standard library only."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import isqrt,prod
import sys
ld=Path(__file__).resolve().parents[1]/'long-divisors'
assert sha256((ld/'reclaim52.py').read_bytes()).hexdigest().startswith('0375b378')
sys.path.insert(0,str(ld))
from reclaim52 import floor_rough, K, GRID, DEN
def down(x): return x.numerator//x.denominator
def up(x): return -down(-x)

def costs():
    # Positive slope drops as in LD52 and smooth97.py.
    total=0; w={}
    for i in range(3050,1999,-1):
        v=floor_rough(i)
        if v>total:
            w[i]=F(v-total,DEN)
            total=v
    assert len(w)==992 and (min(w),max(w))==(2057,3048)
    D=10**25
    lo=hi=0; sl=su=D; low=[]; high=[]
    for i in range(4800):
        if i in w:
            nl=sl-up(2*w[i]*hi/K)
            nu=su-down(2*w[i]*lo/K)
            sl,su=nl,nu
        assert 4*D//5<sl<=su<=D
        low.append(sl); high.append(su)
        lo+=sl//GRID
        hi+=(su+GRID-1)//GRID
    assert F(D,lo)<5
    # convolution at 1/2, each cell of length 1/10000
    def lower(z):
        return F(sum(z[j]*z[4999-j] for j in range(200,4800)),GRID*hi*hi)
    def upper(z):
        return F(sum(z[j]*z[4999-j] for j in range(200,4800)),GRID*lo*lo)
    c0=lower(low); c1=upper(high)
    delta=F(1,10**12)
    # L1 translation cost <= 5*delta/2 and normalization adjustment
    # of another 5*delta/2, divided by 1-5*delta/2.
    toll=F(11)*5*delta/(1-5*delta/2)
    v=c0-toll+F('.20570236722')
    print('C0 lower/upper at 1e16:',down(c0*10**16),up(c1*10**16))
    print('toll upper at 1e16:',up(toll*10**16))
    print('gate lower at 1e16:',down(v*10**16))
    assert v>F('2.17586184757')
    I0=F(sum(z*z for z in high),GRID*lo*lo)
    I=I0+F(25)*delta/2/(1-5*delta/2)**2
    m=c1+toll
    uk=K*I/2
    print('upper I0,I,K_F,U,M,gap at 1e16')
    print([up(x*10**16) for x in (I0,I,m,uk,m+uk,m+uk-v)])
    return v,uk,m
if __name__=='__main__':costs()

