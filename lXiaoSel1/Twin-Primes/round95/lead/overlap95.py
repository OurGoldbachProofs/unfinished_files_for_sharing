"""R95a: same W and optimized fractional semiprime transfer. No floating-point pricing.
Inputs: R86b stored upper rows, LD13 mass bounds and batch30's lower-band cap.
No previous C# search or Lean executable is launched.
"""
import re,ast,sys,hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
assert __debug__
root=Path(__file__).resolve().parents[2]
def src(rel,prefix):
    raw=(root/rel).read_bytes()
    assert hashlib.sha256(raw).hexdigest().startswith(prefix)
    return raw.decode('utf8')
src("round84/lead/threshold.py","1b01f89ebd")
src("round90/long-divisors/slice_check.py","6b978e146f")
sys.path.insert(0,str(root/"round90/long-divisors"))
from slice_check import K,log,mass,m3
from threshold import show
p74=src("round74/lead/price.py.txt","ebe5459e78")
p72=src("round72/lead/bounds.py.txt","d241066483")
p86=src("round86/lead/fixed86.py","4c3f76f42b")
def array(s,key):
    return ast.literal_eval(re.search('^'+key+r'=(\[.*?\])$',s,re.M)[1])
row3=array(p74,'rows')
row4=array(p74,'rows4')
PRICE=array(p86,'PRICE')
assert len(row3)==30 and len(row4)==13 and len(PRICE)==128
old=np.array([0]*605+ast.literal_eval(re.search(r'^old=np.array\(\[0\]\*605\+(\[.*?\]),dtype=',p72,re.M)[1]),dtype=np.int64)
assert len(old)==626 and (old[:-1]<=old[1:]).all()
R=18000
D=10**15
Q=10**6
b=F('.206')
u=F(2,7)
alpha=F('.568')
cut=alpha/(2+alpha)
assert b<cut<F(1,4) and (2-alpha)/alpha>1/(1-2*cut)
# Maximum of the old credit and the 278/1000 axis already priced in R93r-B.
def idx(i):return i*R//1000
def strip(i):
    total=0
    for j in range(idx(200)+1,min(i,5*R//24)+1):
        t=5*(5*R//8-i-1)
        if t>10*j:
            assert t<15*j
            total+=20*R*D*(t-10*j)//(j*t*t)
    return total
def discounts():
    A0=F(10,3)-F(65011441946548,D)
    base=int((A0-K)*D)
    assert F(base,D)==A0-K
    M=np.zeros(R,dtype=np.int64)
    def medium(i,t):
        return max(0,14699938849160+t+row4[(i*2000//R)//5-111]-65011441946548-base)
    for i in range(idx(279),idx(309)):
        M[i]=medium(i,row3[i*1000//R-279])
    M2=M.copy()
    for i in range(idx(278),idx(279)):
        M2[i]=medium(i,83944610933623)
    v=[max(PRICE[i*1000//R-206],strip(i)) for i in range(idx(206),R//3)]
    check=[0,0]
    # Four cases: 0 unchanged W; 1 fractional; 2 further subtract the 3/20 source;
    # 3 fractional plus the 3/20 source.
    saved=[0]*4
    lost={}
    cells=0
    for i in range(idx(206),R//3):
        j=np.arange(i+2,(R-i-3)//2+1,dtype=np.int64)
        k=R-i-j
        if len(j)==0:continue
        cells+=len(j)
        assert (j+1<=k-2).all()
        dd=np.maximum(np.minimum(5*(R-j-1),2*R+3*j),np.minimum(5*(R-k),2*R+3*(k-2)))
        dd=dd*1000//(5*R)
        assert dd.min()>=0 and dd.max()<=625
        alt=np.maximum(old[dd]-base,0) if i>=idx(210) else 0
        def unit(L):
            w=np.maximum(np.maximum(L[i],L[j])+v[i-idx(206)],alt)
            assert w.min()>=0 and w.max()<10**14
            val=w*R//((i+1)*(j+1)*k)
            assert val.max()<10**8
            return val
        check[int(i>=idx(265))]+=int(unit(M).sum())
        h=unit(M2)
        # D3=8xy-2*(1-2z)_+^2, upper ends for the absolute debits.
        d3=(8*i*j-2*np.maximum(R-2*(k-2),0)**2)*Q//(R*R)
        assert d3.min()>=0 and d3.max()<=Q
        debitI=(4*alpha*(i+1)*(R-i-1)*Q/(R*R) if F(i,R)<cut else F())
        debitU=(F(30*Q,49) if F(i+1,R)>u else F())
        s0=saved.copy()
        for index,debit in enumerate([F(),debitI,debitU,debitU+debitI]):
            credit=np.maximum(d3-(-(-debit.numerator//debit.denominator)),0)
            assert credit.max()<=Q
            saved[index]+=int((credit*h//Q).sum())
        if debitI:
            lost[i]=saved[0]-s0[0]-saved[1]+s0[1]
            assert lost[i]==saved[2]-s0[2]-saved[3]+s0[3] and lost[i]>=0
    print("cells, legacy check, credits (/1e15)",cells,check,saved)
    assert check==[1893983329762,1163768472703] and cells==3935365
    assert saved==[1808363311628,1553522584507,1443926152037,1189085424916]
    assert len(lost)==274 and sum(lost.values())==saved[0]-saved[1]
    return [F(y,D) for y in saved],lost
def tailprice():
    # K times 8 integral [log(2/(2-alpha))+log(1-2x)-log(1-x)]_b^cut.
    rlo=log((2-alpha)/alpha)
    def antix(x,up):
        return (x*log(2/(2-alpha),up)
                +(1-2*x)*(log(1/(1-2*x),up)+1)/2
                -(1-x)*(log(1/(1-x),not up)+1))
    free=8*K*(antix(cut,False)-antix(b,True))
    paid=4*alpha*(cut-b)
    joint=paid*(4-K*rlo)-free
    show("deleted K-tail",free)
    show("ordinary paid piece",paid)
    show("increase before reprice",joint,True)
    return paid,joint
def adaptive(lost):
    # All arguments lie in [1,3]. Positive atanh series, one geometric tail.
    def ll(x,up):
        assert 1<=x<=3
        t=(x-1)/(x+1)
        return 2*sum(t**i/i for i in range(1,98,2))+(2*t**99/(99*(1-t*t)) if up else 0)
    def prim(x,up):
        return (x*ll(2/(2-alpha),up)+(1-2*x)*(ll(1/(1-2*x),up)+1)/2
                -(1-x)*(ll(1/(1-x),not up)+1))
    r=ll((2-alpha)/alpha,False)
    fees=[]
    for i,z in lost.items():
        l=F(i,R); rgt=min(F(i+1,R),cut)
        tail=prim(rgt,False)-prim(l,True)
        price=4*alpha*(rgt-l)*(4-K*r)-8*K*tail+F(z,D)
        num=-(-price.numerator*D//price.denominator)
        assert num>0
        fees.append((i,z,num))
    out=''.join('%d,%d,%d\n'%row for row in fees)
    print("rows i,lost,fee",fees[0],fees[-1],"sum",sum(v for i,z,v in fees),
          "sha256",hashlib.sha256(out.encode()).hexdigest())
    if '--table' in sys.argv: print(out,end='')
    for rho in (F(1),F(2)):
        paid=sum(max(0,4*alpha*rho*(min(F(i+1,R),cut)-F(i,R))-F(n,D)) for i,z,n in fees)
        print("stress hypothetical density",rho,"effective debit removed by positive part",float(paid))
    return F(sum(v for i,z,v in fees),D)
def run():
    saved,lost=discounts();paid,joint=tailprice()
    src15=F(30,49)*(K*m3(u)[0]-F(3,20))
    show("source saving before reprice",src15)
    assert src15>0
    U=K*mass(b)[1]
    old=F('3.79095')-F('.374572497')
    ordinary=F('2.746262020')
    pay=adaptive(lost)
    assert joint+saved[0]-saved[1]<=pay<F('.028151448')
    print("debit incl lost discounts, rounded by row",float(pay))
    for c in range(4):
        piece=paid if c%2 else 0
        cap=U-saved[c]+(joint if c%2 else 0)-(src15 if c>=2 else 0)
        threshold=old-cap
        rounded=old-(U-saved[c//2*2]+(pay if c%2 else 0)-(src15 if c>=2 else 0))
        assert rounded>F(['2.74708571','2.71893427','2.74736275','2.71921130'][c])
        if c%2:assert rounded-ordinary+piece>F(['.00716984','.00744687'][c//2])
        print(("direct", "fractional")[c%2],("either","minus")[c//2])
        for name,t,up in [('cap',cap,True),('threshold',threshold,False),
                          ('threshold+ordinary-paid',threshold+piece,False),
                          ('diagnostic margin',threshold-ordinary+piece,False)]:
            show(name,t,up)
if __name__=="__main__":
    run()
