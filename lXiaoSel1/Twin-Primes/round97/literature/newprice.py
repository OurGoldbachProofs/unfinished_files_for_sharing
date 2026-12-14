"""R97-L1c. LD40 replacement in the R97-L1b envelope; see newprice.md."""
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
import sys,hashlib
import return97 as b
from return97 import c,N,H,Q,mode,cuts,prep,refund
folder=Path(__file__).resolve().parent.parent/'long-divisors'
for p,h in ((folder/'adaptive40.py','ccf55e99'),(Path(b.__file__),'29c047ad')):
    assert hashlib.sha256(p.read_bytes()).hexdigest().startswith(h)
sys.path.insert(0,str(folder))
import adaptive40 as l
choices=[F(i,1000) for i in (0,540,550,560,564,568,570,572)]
def go(table):
    tot={v:[0]*9 for v in cuts}
    cnt=[[0]*len(choices) for m in mode]
    for i in range(N//75,N//7):
        _,k,m0,m1,*_=c.ab(i)
        n0,n1=c.central(i,k);v0,v1=c.moving(i)
        A=n0+v0+m0; B=n1+v1+m1
        j=1000*i//N
        opts={z:c.ceilQ(A-z*B+c.tail(i,z)) for z in choices}
        # .572 has threshold 18/143. True lower grid of the return strip
        # and the last endpoint of the moving piece exceed this.
        assert (c.ell4(i+1)//4)*143>18*(N-i)
        assert c.d(i+1)*143*5>18*21*(N-i)
        z=b.prep(i)
        refs={v:price(z,v) for v in choices}
        rows=[]
        for idx,m in enumerate(mode):
            pay=F(table[m][j],10**6) if j<len(table[m]) else F(10)
            p0=[v+t*pay for t,v in opts.items()]
            p1=[v+t*pay-refs[t] for t,v in opts.items()]
            row=[c.ce(H*min(y)) for y in (p0[:4],p1[:4],p1)]
            if j>=len(table[m]):assert p1[0]==min(p1)
            assert row[2]<=row[1]<=row[0]
            cnt[idx][p1.index(min(p1))]+=1
            rows+=row
        for v in cuts:
            if i>=N//v:tot[v]=[x+y for x,y in zip(tot[v],rows)]
    for m,n in zip(mode,cnt,strict=True):print(m,'lambda counts',n)
    print('V M-old M-fix M-new I-old I-fix I-new II-old II-fix II-new (1e-10)')
    for v,nums in tot.items():
        yy=[c.ce(F(w*4*10**10,N*H)) for w in nums]
        print(v,*yy)
        if v==75:assert yy[::3]==[19309462683,19295122659,19252877502]
def price(z,lam):
    if lam<=F('.568'):return b.refund(z,lam)
    stop=1-1/(2*lam)
    assert stop<=F(18,143)
    val=F(0)
    for s,t,C in z:
        u=min(stop,t)
        if u<=s:continue
        rat=(1-s)/(1-u)
        val+=C*max(F(0),4*lam*(u-s)-2*F(c.loghi(rat.numerator,rat.denominator),Q))
    return F(c.fl(val*H),H)
if __name__=='__main__':
    go(l.costs())
