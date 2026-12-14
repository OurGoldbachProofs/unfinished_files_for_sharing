"""Reprice the frozen double-mark statistic; no update to its definition.
Reuse bridge_check's signed-level helpers and quantile96's unmarked cell rates.
R96b lower bills are recomputed, not copied from the lead penalty.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import numpy as np
import sys
root=Path(__file__).resolve().parents[2]
assert __debug__
for path,head in [('round96/lead/third96.py','c6577243'),('community/batch31/bridge_check.py','2e8c2dbc'),('community/batch30/double_mark_check.py','c20b255b'),('round96/lead/quantile96.py','caa479fa'),('round90/long-divisors/slice_check.py','6b978e14')]:
    assert sha256((root/path).read_bytes()).hexdigest().startswith(head)
sys.path.insert(0,str(root/'round96/lead'))
from quantile96 import K,row,m3,R,Q,D
from third96 import receipts as third
sys.path.insert(0,str(root/"round90/long-divisors"))
from slice_check import log
from bridge_check import offer,gain,Scale

def price(k,N):
    assert 1000<=N<=5000 and N%1000==0
    u=np.arange(79*N//1000,14*N//100, dtype=np.int64)
    if k==2:
        u,v=np.meshgrid(u,np.arange(N//40,14*N//100,dtype=np.int64));keep=u>v
        u,v=u[keep],v[keep]
    if k==3:
        v,w=np.meshgrid(np.arange(N//40,14*N//100,dtype=np.int64),np.arange(N//40,14*N//100,dtype=np.int64));keep=v>w
        v,w=v[keep],w[keep]
        i,j=np.where(u[:,None]>v[None,:])
        u,v,w=u[i],v[j],w[j]
    rows=0
    tot=0
    for i in range((N+6)//7,206*N//1000):
        T=i+1
        U=u+1; y=i+u
        ok=(10*u>N-i)&(6*U<N-T)
        # twice upper first level B0, A1; lower E
        B=N-i-2*u
        A=np.maximum(B,np.minimum(8*U,np.minimum(N+y,2*N-3*y)-2*y))
        if k==1:
            E=np.minimum(8*u,np.minimum(N+y+2,2*N-3*(y+2))-2*(y+2))
            g=gain(E//2,(B+1)//2,u,N)
            norm=U
        elif k==2:
            D=np.maximum(offer(i+v,2,U,0,N),offer(u+v,2,T,0,N))
            b=A-2*v; e=np.minimum(6*v,D-2*(T+U+v+1))
            e=np.maximum(e,b)
            g=(4*N*(e-b)*Scale)//(e*b)
            norm=U*(v+1)
        else:
            V=v+1; W=w+1
            def U2(t):return np.minimum(N+t+2,2*N-3*t)
            old=np.maximum(A-2*v,np.minimum(6*V,np.maximum(U2(i+v),U2(u+v))-2*(i+u+v)))
            D=offer(i+w,2,U,V,N)
            D=np.maximum(D,offer(u+w,2,T,V,N))
            D=np.maximum(D,offer(v+w,2,T,U,N))
            D=np.maximum(D,offer(i+u+w,3,V,0,N))
            D=np.maximum(D,offer(i+v+w,3,U,0,N))
            D=np.maximum(D,offer(u+v+w,3,T,0,N))
            E=D-2*(T+U+V+W)
            g=gain(E//2,(old-2*w+1)//2,w,N)
            norm=U*V*W
        g=np.where(ok,g,0)
        rows+=int((g>0).sum())
        z=g*100000000//norm
        tot+=int(z.sum())*4*i
    f=F(tot,N**2*Scale*10**8)
    print("G",k,N,rows,"%.14f"%f)
    return f

def high_cells():
    assert (R,Q,D)==(18000,10**6,10**15)
    def marked(i):
        return np.where(7*i<2*R,np.minimum(26*Q//100,(4*(i+1)**2*Q+R*R-1)//(R*R)),0)
    c=(30*Q+48)//49
    total=minus=count=0
    for i in range(3708,R//3):
        j,k,h,_,_=row(i)
        count+=len(j)
        if len(j)==0: continue
        assert h.min()>=0 and h.max()<2*10**14
        M=h*R//((i+1)*(j+1)*k)
        W=(8*i*j-2*np.maximum(2*(i+j+2)-R,0)**2)*Q//(R*R)
        W=np.maximum(0,W-marked(i)-marked(j))
        assert W.max()<Q and M.max()<10**8
        total+=int((W*M//Q).sum())
        if 7*i<2*R<7*(i+1): continue
        if 7*i>=2*R: W=np.maximum(0,W-c)
        minus+=int((W*M//Q).sum())
    print("high mesh, credits at 1e-15",count,total,minus)
    assert (count,total,minus)==(3935365,1180399147878,811113490309)
    return F(total,D),F(minus,D)
def fixed_high():
    t=third(6000)
    P,O=(sum(F(4*j,1000*(1000-j))*F(t[j,30][k][0],10**16)
             for j in range(206,226)) for k in [0,1])
    print("P, O, sum",*map(float,(P,O,P+O)))
    assert P>F('.00019325859381') and O>F('.00000009565313') and P+O>F('.00019335424695')
    return P+O
def charge():
    gifts=[price(k,N) for k,N in [(1,4000),(2,3000),(3,1000)]]
    g=sum(gifts)
    print("G total","%.14f"%g)
    assert g>F(".00722437375")
    bill,off,box,full=map(F,('.632687647','.082432314','.141845782','.432803068'))
    base=bill-g+K*(full-off-box)
    up,dn=high_cells()
    source=F(30,49)*(K*m3(F(2,7))[0]-F('.15'))
    print("K, base, source",*[float(x) for x in (K,base,source)])
    receipt=F(".00020942")
    high=fixed_high()
    cut=F(1,75)
    ord75=F("2.5420601")-4*cut-8*cut*log(2*(1-2*cut))
    print("ordinary upper ref",float(ord75))
    for label,cost in [('either',base-up-receipt-high),('minus',base-source-dn-receipt-high)]:
        print(label, 'cost', float(cost), 'floors x1e8')
        assert cost<F('1.299636940' if label=='either' else '1.299364755')
        assert ord75<F('2.417674126') and F('3.80391223')-cost-ord75>F('.08660116')
        floors=['3.85059995','3.80391223','3.80613906','3.80856523','3.81343532']
        print([(z,((F(z)-cost)*10**8)//1) for z in floors])
        print("gaps x1e8 (V75)",[((F(z)-cost-ord75)*10**8)//1 for z in floors[1:]])
if __name__=='__main__': charge()
