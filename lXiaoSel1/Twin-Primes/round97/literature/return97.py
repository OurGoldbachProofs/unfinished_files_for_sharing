"""R97-L1b: genuine ternary and quaternary lower credit in the same B32 bill.
Python 3.10+, NumPy; uses the frozen LD39 signed transfer table, not C# replay.
"""
import sys,hashlib
from fractions import Fraction as F
from pathlib import Path
from contextlib import redirect_stdout
import io
here=Path(__file__).resolve().parent
root=here.parents[1]
ld=root/'round96'/'long-divisors'
b=root/'community'/'batch32'
for path,sha in [(here/'forced.py','924c2f03'),(ld/'labels39.py','a878e44a'),
 (ld/'labels39.txt','1643d467'),(b/'descent_check.py','340e4cef')]:
    assert hashlib.sha256(path.read_bytes()).hexdigest().startswith(sha)
sys.path[:0]=[str(ld),str(b)]
import labels39 as r
import descent_check as c
from forced import low,bad
assert __debug__ and c.N==42000
mode=r.modes
N,H,Q=c.N,c.H,c.Q
choices=[F(0)]+[F(x,1000) for x in (540,545,550,555,560,564,568)]
cuts=(75,60,55,50,45,40)
# Each new piece separated in beta. Lower all constants via the same §3 argument.
def constants():
    for j in range(25):
        v,w=F(j,100),F(j+1,100)
        for L,R,th,a,saved in [(F(0),F(1,15),F('.56'),None,530),
            (F(1,15),F(2,15),F('.6'),F('.19'),605),
            (F(2,15),F('.17'),F('.6'),F('.19'),461),
            (F('.17'),F('.25'),None,F('.18'),336)]:
            l,h=max(v,L),min(w,R)
            if l>=h:continue
            t=(th-h)/(1-h) if th else F(1,2)
            z=low(t,a or F('.17')/(1-h))-bad(a or F('.17')/(1-l))
            price=max(saved*1000,(10**6*z).__floor__())
            assert 0<price<10**6
            yield l,h,F(price,10**6)
bands=list(constants())
def prep(i):
    l,h=F(i,N),F(i+1,N)
    if h>F('.109'):return []
    out=[]
    for L,R,C in bands:
        s=max(h/(1-h),(L-l)/(1-l))
        t=min(F('.14'),(R-h)/(1-h))
        if t>s:
            out.append((s,t,C))
    return out
def refund(z,lam):
    if not lam:return F(0)
    val=F(0)
    stop=1-1/(2*lam)
    assert stop<F('.12')
    for s,t,C in z:
        u=min(stop,t)
        if u<=s: continue
        rat=(1-s)/(1-u)
        val+=C*max(F(0),4*lam*(u-s)-2*F(c.loghi(rat.numerator,rat.denominator),Q))
    return F(c.fl(val*H),H)
def main():
    with redirect_stdout(io.StringIO()):
        table=r.costs((ld/'labels39.txt').read_text())
    tot={v:[0]*9 for v in cuts}
    cnt=[[0]*len(choices) for m in mode]
    for i in range(N//75,N//7):
        _,k,m0,m1,*_=c.ab(i)
        n0,n1=c.central(i,k);v0,v1=c.moving(i)
        A=n0+v0+m0; B=n1+v1+m1
        j=1000*i//N
        use=choices if 1000*(i+1)<=109*N else [choices[k] for k in (0,1,3,5)]
        opts={l:c.ceilQ(A-l*B+c.tail(i,l)) for l in use}
        z=prep(i)
        refs={l:refund(z,l) for l in use}
        rows=[]
        for idx,m in enumerate(mode):
            pay=F(table[m][j],10**6) if j<len(table[m]) else F(10)
            old=[v+l*pay for l,v in opts.items() if l in [choices[t] for t in (0,1,3,5)]]
            fix=[v+l*pay-refs[l] for l,v in opts.items() if l in [choices[t] for t in (0,1,3,5)]]
            new=[v+l*pay-refs[l] for l,v in opts.items()]
            row=[c.ce(H*min(ls)) for ls in (old,fix,new)]
            if j>=len(table[m]):assert new[0]==min(new)
            assert row[2]<=row[1]<=row[0]
            cnt[idx][choices.index(use[new.index(min(new))])]+=1
            rows+=row
        for v in cuts:
            if i>=N//v:tot[v]=[x+y for x,y in zip(tot[v],rows)]
    for m,n in zip(mode,cnt,strict=True):print(m,'lambda counts',n)
    print('V M-old M-fix M-new I-old I-fix I-new II-old II-fix II-new (1e-10)')
    for v,nums in tot.items():
        yy=[c.ce(F(w*4*10**10,N*H)) for w in nums]
        if v==75:assert yy[::3]==[19800215856,19784145253,19658618766]
        print(v,*yy)
if __name__=='__main__':main()
