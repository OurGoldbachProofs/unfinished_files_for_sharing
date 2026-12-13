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
def by_price(R):
    assert R==3000
    blocks=[0]*56
    assert R%500==0 and 1000<=R<=6500
    Q=10**12
    scale=2000*Q
    A=140*R//1000; b=280*R//1000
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
        sums[j]+=a;counts[j]+=n; blocks[200*u//R]+=(2-j)*a
        s=u+v2+w2
        d0=np.maximum(old,hi(u+v2,U+V2))
        d0=np.maximum(d0,2*(U+V2+3*W2))
        # Try t=u+w, v+w or all three. Residual single must pass square test.
        uw=lo(u+w2,U+W2)
        d1=np.maximum(np.where(2*(U+W2+2*V2)<uw,uw,0),np.where(2*(V2+W2+2*U)<sw,sw,0))
        d1=np.maximum(d1,lo(s,s+3))
        a,n=calc(d0,d1,s,w2,U*V2*W2,Lc,V2<u)
        sums[j+2]+=a;counts[j+2]+=n; blocks[200*u//R]+=(2-j)*a
    total=2*(sums[0]+sums[2])+sums[1]+sums[3]
    print('grid',R,'counts',counts,'lower',sums,'raw scale',scale//2,'gain',total,'/',scale,'diagnostic',total/scale)
    assert sum(blocks)==total
    return blocks

"""R20 supplement. Directed integer fourth-position gains, not two independent bounds."""

def fourth(R,clipped=True):
    blocks=[0]*56
    assert R==1400
    A=140*R//1000 if clipped else R//5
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
    for p in range(R//15,280*R//1000 if clipped else A):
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
        blocks[p*200//R]+=(2-int(marked))*int(price.sum())
    print('grid',R,'fourth lower',tot,'diagnostic',(2*tot[0]+tot[1])/(2000*Q))
    assert sum(blocks)==2*tot[0]+tot[1]
    return blocks


def all_buckets():
    first=by_price(3000)
    extra=fourth(1400)
    return [x+y for x,y in zip(first,extra)]

if __name__=='__main__': print(all_buckets())

