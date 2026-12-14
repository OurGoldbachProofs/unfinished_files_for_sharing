"""AL: directed upper grid for the true even partners of far m=1,p.
The analytic transfer is external to the arithmetic here. Standard library.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import prod, factorial
import sys
LD=Path(__file__).resolve().parents[1]/'long-divisors'
sys.path.insert(0,str(LD))
assert sha256((LD/'refund65.py').read_bytes()).hexdigest().startswith('2b3b2ff8')
from refund65 import curve, K, GRID, up, down, lg
S=10**11
ROUND=10**17
ERR=F(3,10**10)
def run(n,k,delta,y):
    assert GRID%n==0 and (delta*n).denominator==1
    d=int(delta*n)
    assert d>0 and k*d<n
    flo=[]; fhi=[]
    for i in range(n+1):
        h=i*GRID//n
        g=F(1) if h>=4800 else y[h]
        if h==0: flo.append(S); fhi.append(S)
        elif h>=4800: flo.append(0); fhi.append(0)
        else:
            flo.append(max(0,down(S*(1-g-ERR))))
            fhi.append(min(S,up(S*(1-g))))
    masks=range(1<<k)
    parity=[m.bit_count()%2 for m in masks]
    full=(1<<k)-1
    blocks=[(1<<i) for i in range(k)]
    # Build all sorted grid cubes in the first k-1 coordinates; the last
    # coordinate is the residual, and must be >= the actual previous one.
    def rows(i,tot,prefix):
        if len(prefix)==k-1:
            yield prefix,tot
            return
        for q in range(i,(n-tot)//(k-len(prefix))+1):
            yield from rows(q,tot+q,prefix+(q,))
    tally=0
    count=0
    sl=[0]*(1<<k); sh=[0]*(1<<k)
    lo=[0]*(1<<k); hi=[0]*(1<<k)
    for ix,total in rows(d,0,()):
        lower=ix+(max(ix[-1],n-total-(k-1),d),)
        upper=tuple(i+1 for i in ix)+(n-total,)
        if lower[-1]>upper[-1]:
            continue
        count+=1
        for m in range(1,1<<k):
            bit=m&-m
            a=bit.bit_length()-1
            sl[m]=sl[m^bit]+lower[a]
            sh[m]=sh[m^bit]+upper[a]
        for m in masks:
            u=max(sl[m],n-sh[full^m])
            v=min(sh[m],n-sl[full^m])
            if u>v:
                raise AssertionError((n,k,ix,m,u,v))
            if parity[m]:
                lo[m]=-fhi[u]; hi[m]=-flo[v]
            else:
                lo[m]=flo[v]; hi[m]=fhi[u]
        for a in blocks:
            for m in masks:
                if m&a:
                    lo[m]+=lo[m^a]; hi[m]+=hi[m^a]
        q=sum(max(abs(lo[m]),abs(hi[m]))**2 for m in range(1,1<<k,2))
        tie=prod(factorial(ix.count(a)) for a in set(ix))
        bot=S*S*prod(lower)*tie
        tally+=(n*ROUND*q+bot-1)//bot
    return count,tally,F(tally,ROUND)
def total_semi(y,i0,i1):
    s=F(0)
    for i in range(i0,i1):
        g=min(1,y[min(4800,i+1)]+ERR)
        s+=2*g*g*(lg(F(i+1,i),True)+lg(F(GRID-i,GRID-i-1),True))
    return s
def main():
    _,y=curve()
    assert 1-y[-1]<F(2,10**10)
    print('D semipartner upper at 1e12:',up(10**12*K*total_semi(y,2000,2500)),flush=True)
    print('Common D half/triple lower at 1e12:',
          down(10**12*F(336,1000)/2*F(9,64)*(lg(F(5,4))-F(1,20))),flush=True)
    grids=[(1000,4,F('.206')),(400,4,F('.135')),(400,6,F('.135'))]
    if '--fast' in sys.argv:
        grids[-1]=(200,6,F('.135'))
    price={}
    for N,k,x in grids:
        rows,t,v=run(N,k,x,y)
        print('grid',N,k,x,'cells, 1e17, K*cap at 1e12:',rows,t,up(10**12*K*v),flush=True)
        price[x]=price.get(x,F(0))+K*v
    print('paired even partners other than semiprime, directed K cap 1e12:',
          {str(x):up(10**12*v) for x,v in price.items()})
if __name__=='__main__': main()

