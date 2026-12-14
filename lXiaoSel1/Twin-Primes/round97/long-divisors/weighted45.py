"""LD45: upper charge for B+W.  Directed integers throughout.  Run with asserts."""
from pathlib import Path
import sys
from fractions import Fraction as F
from math import factorial, comb
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'repository'))
from single97 import linear
sys.path.insert(0,str(HERE.parents[1]/'round16'/'lead'))
from prefix_budget import profile
import numpy as np

def first(N=20000,R=700000,S=10**14):
    # s = 7 t(x).  Charge eta=min(.5,1.26-4x(1-x)).
    assert R%1400==N%10==0
    fl,Fh=linear(N,S)
    base=F(7*Fh[42*N//10],S)
    total=0
    for i in range(R//7+1,265*R//1000+1):
        t2=max(6*R//5-2*i,min(R-i,2*R-5*i))
        s=(7*N*t2)//(2*R)
        eta=min(R*R//2,126*R*R//100-4*i*(R-i))
        assert 2*N<=s<=4*N and eta>0
        total+=7*fl[s]*eta//i
    lab=F(total,S*R*R)
    print("base, mark, initial",float(base),float(lab),float(base-lab))
    return base-lab

def excess(N=14000,Q=10**9):
    # last coordinate y eliminated, the remaining k-1 coordinates unordered.
    assert N%1400==0
    a=N//7; b=265*N//1000
    wd=24
    def pack(lo,hi):
        c=[0]*lo+[(Q+i-1)//i for i in range(lo,hi)]
        return sum(c),int.from_bytes(b''.join(i.to_bytes(wd,'little') for i in c),'little')
    s,f=pack(a,b); t,g=pack(b,N)
    assert (s+t)**5<256**wd
    mask=(1<<(8*wd*(N+1)))-1
    def powers(X):
        x=[1]
        for r in range(5):
            x.append((x[-1]*X)&mask)
        return x
    p=powers(f);q=powers(g)
    K=F(3243310,10**6)
    e=F(0)
    for k in range(4,7):
        num=0
        for j in range(2,k):
            table=((p[j]*q[k-1-j])&mask).to_bytes(wd*(N+1),'little')
            for h in range((k-1)*a,N-a):
                x=int.from_bytes(table[wd*h:wd*(h+1)],'little')
                m=max(N-h-(k-1),a)
                num+=comb(k-1,j)*x*(j-2+(m<b))*((N*Q+m-1)//m)
        v=K*num/(2*factorial(k)*Q**k)
        print(k,"excess",float(v))
        e+=v
    print("total excess",float(e))
    return e

# R16 prefix_budget.py run, with A=R/7, b=R/4; stop the improvements
# at u=.25 to avoid any dependence on the taper of the mark. 
def prefix(R):
    assert R%140==0 and 1000<=R<=6500
    Q=10**12
    scale=2000*Q
    A=R//7; b=R//4
    Uc=profile(True); Lc=profile(False)
    # Endpoints for theta in units of 1/(2R).
    def lo(t,T):return np.minimum(R+t,2*R-3*T)
    def hi(t,T):return np.minimum(5*R//4,np.minimum(R+T,2*R-3*t))
    def calc(level,better,s,z,den,cs,ok):
        # All arguments are integer arrays of the same shape.
        sel=ok & (better>level) & (level<2*s+8*z)
        if not sel.any():return 0,0
        B=(level-2*s)[sel]; D=(better-2*s)[sel]
        Z=z[sel]; W=den[sel]
        assert (B>=R//10).all() and (D>B).all() and (W>0).all()
        # 2/(old-S)=4R/B; i/10 * z/R is a/(2R) when a=i*z/5.
        assert 20*R*Q<2**60 and 81000*Q<2**60
        gain=0
        for i,c in cs:
            M=np.minimum(5*D,i*Z)
            gain+=c*np.maximum(4*R*Q//B-(20*R*Q+M-1)//M,0)
        amount=gain//W
        assert len(W)*int(amount.max())<2**62
        return int(amount.sum()),len(W)
    v1=np.arange(R//20,A,dtype=np.int64)
    v2,w2=np.meshgrid(np.arange(R//30,A,dtype=np.int64),np.arange(R//30,A,dtype=np.int64))
    ok=w2+1<v2
    v2=v2[ok];w2=w2[ok];V2=v2+1;W2=w2+1;sw=lo(v2+w2,V2+W2)
    sums=[0]*4;counts=[0]*4
    for u in range(R//15,b):
        U=u+1;j=0 if u<A else 1
        old=max(6*R//5,hi(u,U))
        s=u+v1;new=lo(s,s+2)
        a,n=calc(np.full_like(s,old),new,s,v1,U*(v1+1),Uc,v1+1<u)
        sums[j]+=a;counts[j]+=n
        s=u+v2+w2
        d0=np.maximum(old,hi(u+v2,U+V2))
        d0=np.maximum(d0,2*(U+V2+3*W2))
        # Try t=u+w, v+w or all three. Residual single must pass square test.
        uw=lo(u+w2,U+W2)
        d1=np.maximum(np.where(2*(U+W2+2*V2)<uw,uw,0),np.where(2*(V2+W2+2*U)<sw,sw,0))
        d1=np.maximum(d1,lo(s,s+3))
        a,n=calc(d0,d1,s,w2,U*V2*W2,Lc,V2<u)
        sums[j+2]+=a;counts[j+2]+=n
    total=2*(sums[0]+sums[2])+sums[1]+sums[3]
    print('grid',R,'counts',counts,'lower',sums,'raw scale',scale//2,'gain',total,'/',scale,'diagnostic',total/scale)
    return total,scale

if __name__=='__main__':
    assert __debug__
    v=first()+excess()
    print('before prefix',float(v))
    v-=F(*prefix(3500))
    assert v<F('3.233451475890')
    print('B+W less than',float(v))
