"""LD66. Directed slope, Dickman moments and exact squarefree support tests."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import comb
from reclaim52 import floor_rough, K, GRID, DEN, down, up
assert sha256(Path(__file__).with_name('reclaim52.py').read_bytes()).hexdigest().startswith('0375b378')
def slope():
    w={}; prev=0
    for i in range(3050,1999,-1):
        a=floor_rough(i)
        if a>prev: w[i]=F(a-prev,DEN); prev=a
    assert (len(w),min(w),max(w))==(992,2057,3048)
    D=10**25
    d0=d1=D; y0=y1=0; L=[]; U=[]; drops={}
    for i in range(4800):
        if i in w:
            a=down(2*w[i]*y0/K); b=up(2*w[i]*y1/K)
            drops[i]=a,b
            d0-=b;d1-=a
        assert 4*D//5<d0<=d1<=D
        L.append(d0); U.append(d1)
        y0+=d0//GRID; y1+=up(F(d1,GRID))
    drops[4800]=d0,d1
    assert all(0<=5000-i<4800 for i in drops)
    z=F(D,2*10**12) # (y/D) * Z0 = (y-z)/D
    lo=sum(a*L[5000-i] for i,(a,b) in drops.items())/(y1-z)**2
    hi=sum(b*U[5000-i] for i,(a,b) in drops.items())/(y0-z)**2
    assert F('5.02640')<lo<=hi<F('5.02642')
    equal=sum(5000-i in drops for i in drops)
    print('jumps, ordered ties, slope 1e16:',len(drops),equal,down(lo*10**16),up(hi*10**16))
def moments():
    # t*rho(t)=int_0^1 rho(t-u)du. First two normalized moments.
    x=[F(1)]
    for j in range(20):
        x.append(sum(comb(j,i)*x[i]/(j-i+1) for i in range(j+1)))
    assert x[:3]==[1,1,F(3,2)]
    for j in range(1,len(x)):
        # Independent cumulant recurrence (kappa_i=1/i).
        assert x[j]==sum(comb(j-1,i-1)*x[j-i]/i for i in range(1,j+1))
    print('Dickman first two moments:',x[1],x[2],len(x)-1)
def toy():
    from refund65 import curve
    y=curve()[1]
    X=1<<16; Y=4; lpf=[0]*(2*X+3)
    for p in range(2,len(lpf)):
        if lpf[p]==0:
            for d in range(p,len(lpf),p):lpf[d]=p
    f={d:1-y[(d**625).bit_length()-1] for d in range(1,256) if (d**625).bit_length()-1<4800}
    for h in (-2,2):
        rows=[0]*6; npos=nneg=0
        for n in range(X+1,2*X+1):
            if lpf[n+h]!=n+h:continue
            m=n; t=[]
            while m>1:
                p=lpf[m]; t.append(p);m//=p
            if min(t)<=Y or len(t)!=len(set(t)):continue
            rows[0]+=1
            qlist={1:1}
            for p in t: qlist.update({p*q:-a for q,a in qlist.items()})
            R2={r:sum(a*f.get(d,0) for d,a in qlist.items() if r%d==0)**2 for r in qlist}
            C={q:a*(sum(x for d,x in R2.items() if q%d==0)-2) for q,a in qlist.items()}
            assert sum(C.values())==(-1)**len(t)*R2[n]
            for q in C:
                if q>256 and q==lpf[q]:
                    assert C[q]==0; rows[1]+=1
            a,b=(sum(C[q] for q in C if q>D and q!=lpf[q]) for D in (256,256*Y))
            cut=[q for q in C if 256<q<=256*Y and q!=lpf[q]]
            assert a-b==sum(C[q] for q in cut)
            assert all(n//q>1 for q in cut)
            rows[2]+=len(cut); rows[3]+=n!=lpf[n]
            rows[4]+=sum(C[q]>0 for q in cut); rows[5]+=sum(C[q]<0 for q in cut)
        print('support toy',h,rows)
if __name__=='__main__':slope();moments();toy()
