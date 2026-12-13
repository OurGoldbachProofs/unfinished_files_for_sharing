"""R21. Unit price on every mark. Mass, first estimate, four positions.
Adapted from R15 parity_budget, R16 prefix_budget and R20 fourth_check.
Python 3 / NumPy; all decisions use integer arithmetic. No prime-pair input."""
import numpy as np
from fractions import Fraction as F

def evaluate(A0,B0,N=500000):
    assert __debug__ and N%1000==0
    Q=10**10
    hi=2**63-1
    assert 200*N*Q<hi
    a,b=N*A0//1000,N*B0//1000
    assert 8*a>N and 2*a+4*b>N and 2*b<N
    coord=np.arange(N,dtype=np.int64)
    def run(up):
        # index i labels (i/N,(i+1)/N). Store directed Q*densities.
        D={}
        costs=[]
        for length in range(1,8):
            T={}
            for l in range(min(3,length)+1):
                k=length-l
                if k*a+l*b>=N: continue
                start=k*a+l*b
                stop=N if l>0 else min(N,k*b)
                res=np.zeros(N,dtype=np.int64)
                if length==1:
                    res[start:stop]=N*Q
                else:
                    for pred,lo,high in (((k-1,l),a,b),((k,l-1),b,N)):
                        if pred not in D: continue
                        cs=D[pred]
                        # r=z-v ranges inside [(i-high)/N,(i+1-lo)/N].
                        # It contains [(i+1-high)/N,(i-lo)/N] always.
                        left=np.maximum(coord[start:stop]-high+(1-up),0)
                        right=coord[start:stop]-lo+up
                        res[start:stop]+=cs[right]-cs[left]
                den=coord[start:stop]+(1-up)
                assert int(res.max())<=180*N*Q
                res[start:stop]=(res[start:stop]+up*(den-1))//den
                if k>=2 and length>=3:
                    # Exact target z=1, hence no shift ambiguity in final integral.
                    sm=0
                    for pred,lo,high in (((k-1,l),a,b),((k,l-1),b,N)):
                        if pred not in D: continue
                        cs=D[pred]
                        sm+=int(cs[N-lo])-int(cs[N-high])
                    costs.append((k,l,F((k-1)*sm,N*Q)))
                assert 0<=int(res.min())<=int(res.max())<=90*Q
                T[k,l]=np.concatenate(([np.int64(0)],np.cumsum(res,dtype=np.int64)))
            D=T
        return costs
    down,up=run(0),run(1)
    for (k,l,v),(kk,ll,w) in zip(down,up):
        assert (k,l)==(kk,ll) and v<=w
        print(k,l,float(v),float(w))
    e0,e1=[sum(row[-1] for row in arr) for arr in (down,up)]
    print('mass',float(e0),float(e1))
    return e0,e1

"""R15 integer enclosure, no floating-point assertions."""
from math import gcd
from functools import lru_cache
Q0=10**14
def hi(a,b):return (a+b-1)//b
@lru_cache(None)
def logbase(a,b):
    assert b<=a<=2*b
    u=a-b;v=a+b
    h=Q0*u//v;t=0
    for j in range(21):
        t+=2*h//(2*j+1)
        h=h*u*u//(v*v)
    return t
def lo(a,b):
    assert b<=a<=64*b
    k=0
    while a>2*b:b*=2;k+=1
    d=gcd(a,b)
    return logbase(a//d,b//d)+k*logbase(2,1)
def up(a,b):return lo(a,b)+1024

def price(A0,B0):
    R=200000
    a=A0*R//1000
    b=B0*R//1000
    assert a*5>3*R//5>=3*a and B0<=265
    z=3*R//5-3*a
    m=40000; u=Q0
    for j in range(m):
        u+=hi(up(a*m+z*(j+1),a*m)*z,2*a*m+j*z)
    u=hi(10*u,3)
    def t(i):return max(6*R//5-2*i,min(R-i,2*R-5*i))
    M=0
    for i in range(a,b):
        tt=t(i+1)
        assert max(4*a,2*R//3)<tt<=8*a
        M+=4*R*lo(tt-2*a,2*a)//((i+1)*t(i))
    print("U M",u/Q0,M/Q0)
    return F(u-M,Q0)

"""Directed R16 prefix corrections to R15's upper estimate. Run with assertions."""
from fractions import Fraction as F
import numpy as np
# Return lower integer slope profile in thousandths.
def profile(upper):
    def logup(x):
        z=(x-1)/(x+1)
        assert 0<=z<=F(1,2)
        return 2*sum(z**(2*j+1)/(2*j+1) for j in range(21))+2*z**43/(43*(1-z*z))
    def slope(i):
        s=F(i,10)
        r=1-s/(s-1)*logup(s-2) if upper else s/(s-1)-logup(s-1)
        return int(r*1000)
    a=30 if upper else 21
    c=[slope(i) for i in range(a,41)]+[0]
    return [(i,c[i-a]-c[i+1-a]) for i in range(a,41)]
def run(R,A0,B0):
    assert R%1000==0 and 1000<=R<=6500
    Q=10**12
    scale=2000*Q
    A=A0*R//1000; b=B0*R//1000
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
        if u<=R//5<=u+1: continue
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
    total=2*sum(sums)
    print('grid',R,'counts',counts,'lower',sums,'raw scale',scale//2,'gain',total,'/',scale,'diagnostic',total/scale)
    return F(total,scale)

"""R20 supplement. Directed integer fourth-position gains, not two independent bounds."""

def fourth(R,A0,B0):
    clipped=True
    assert R==1400
    A=A0*R//1000
    # Units 1/(2R)
    def lo(t,T):return np.minimum(R+t,2*R-3*T)
    def hi(t,T):return np.minimum(5*R//4,np.minimum(R+T,2*R-3*t))
    cap=6*R//5
    Q=10**12
    cs=profile(True)
    rs=[]
    for q in range(R//30+4,A):
        r,s=np.tril_indices(q-1,-2)
        z=(r>=R//30)&(s>=R//30)&(q+q+3*r<cap//2)
        r=r[z].astype(np.int64);s=s[z].astype(np.int64)
        if len(s):rs.append((np.full_like(r,q),r,s))
    qr,rr,sr=(np.concatenate(v) for v in zip(*rs))
    tot=[0,0]
    for p in range(R//15,B0*R//1000):
        if clipped and (p<=R//5<=p+1 or p==A): continue
        marked=clipped and p>A
        P=p+1
        sel=(qr+1<p)&(2*(P+qr+1+3*(rr+1))<cap)&(cap<2*(p+qr+rr+5*sr))
        if not sel.any():continue
        q=qr[sel];r=rr[sel];s=sr[sel]
        j=p+q+r
        n=j+s
        # Upper envelope of any actual old choice. Ignore ineligible singleton tests.
        B=np.maximum(max(cap,int(hi(p,p+1))) if clipped else cap,hi(p+q,p+q+2))
        for x,width in [(p+r,2),(q+r,2),(j,3)]:B=np.maximum(B,hi(x,x+width))
        # All new candidates contain the last prime.
        D=lo(n,n+4)
        for x,t in [(p,q+r+s),(q,p+r+s),(r,p+q+s)]:
            y=lo(t,t+3)
            D=np.maximum(D,np.where(2*(t+3+2*(x+1))<y,y,0))
        for x,y,t in [(q,r,p+s),(p,r,q+s),(p,q,r+s)]:
            v=lo(t,t+2)
            good=2*(t+2+np.maximum(2*(x+1),x+1+2*(y+1)))<v
            D=np.maximum(D,np.where(good,v,0))
        ok=(B<D)&(B<2*(n+4*s))
        if not ok.any():continue
        U=(B-2*n)[ok];V=(D-2*n)[ok];S=s[ok]
        assert (S>=R//31).all() and (U>=2*S).all()
        assert 20*R*Q<2**60 and 130000*Q<2**60
        gain=0
        for i,k in cs:
            M=np.minimum(5*V,i*S)
            gain+=k*np.maximum(4*R*Q//U-(20*R*Q+M-1)//M,0)
        price=gain//(P*(q[ok]+1)*(r[ok]+1)*(S+1))
        assert len(price)*int(price.max())<2**62
        tot[int(marked)]+=int(price.sum())
    print('grid',R,'fourth lower',tot,'diagnostic',(2*sum(tot))/(2000*Q))
    return F(2*sum(tot),2000*Q)



def report(A0,B0):
    e0,e1=evaluate(A0,B0)
    base=price(A0,B0)
    p23=run(3000,A0,B0)
    p4=fourth(1400,A0,B0)
    g=base-p23-p4
    assert g>0
    old=F(10,3)-F(".06501144")
    c2=F(up(147,53),Q0)
    val=(1+c2)*g+old*e1
    print(A0,B0,"base",float(base),"g",float(g),"debt",float(old*e1),"rhs",float(val))
    return g,e1,val
if __name__=='__main__':
    assert __debug__
    for a,b,gb,eb,jb in [(132,245,"1.962873",".668975","6.151701"),(130,265,"1.649023",".874671","6.189963"),(132,265,"1.723964",".828563","6.190660")]:
        G,E,J=report(a,b)
        assert G<F(gb) and E<F(eb) and J<F(jb)
        print("symmetric cap",float((J-F(".00027510"))/2), "signed",float((J-F(".00027510"))/2*F(".73654")))
