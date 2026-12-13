"""R34: restrict R20 upper and R27/16 lower certificates to initial exponent below .18 or 1/6. Run with assertions."""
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
def run(R,cap):
    """R grid denominator. cap an upper bound for d0 in units .001."""
    assert R%1000==0 and 1000<=R<=5000 and 600<=cap<=625
    Q=10**12
    Uc=profile(True); Lc=profile(False)
    def lo(t,T):return np.minimum(R+t,2*R-3*T)
    def hi(t,T):return np.minimum(5*R//4,np.minimum(R+T,2*R-3*t))
    def calc(level,better,s,z,den,cs,ok,real=None):
        sel=ok & (better>level) & (level<2*s+8*z)
        if not sel.any():return 0,0
        B=(level-2*s)[sel]; D=(better-2*s)[sel]
        Z=z[sel]; W=den[sel]
        assert (B>=R//10).all() and (D>B).all() and (W>0).all()
        assert 20*R*Q<2**60 and 81000*Q<2**60
        gain=0
        for i,c in cs:
            M=np.minimum(5*D,i*Z)
            gain+=c*np.maximum(4*R*Q//B-(20*R*Q+M-1)//M,0)
        amount=gain//W
        assert len(W)*int(amount.max())<2**62
        return int(amount.sum()),0 if real is None else int(amount[real[sel]].sum())
    # Keep only p<.2, so every first prime passes for all base exponents
    # after taking one-sided compact subsets and removing slack.
    A=int(R*A0)
    old=2*R*cap//1000
    q1=np.arange(R//20,A,dtype=np.int64)
    q,r=np.meshgrid(np.arange(R//30,A,dtype=np.int64),np.arange(R//30,A,dtype=np.int64))
    ok=r+1<q
    q=q[ok];r=r[ok];V=q+1;W=r+1;qr=lo(q+r,V+W)
    first=second=extra=0
    for p in range(R//15,A):
        U=p+1
        z=p+q1
        a,_=calc(np.full_like(z,old),lo(z,z+2),z,q1,U*(q1+1),Uc,q1+1<p)
        first+=a
        z=p+q+r
        d1=np.maximum(old,hi(p+q,U+V))
        floor=np.maximum(d1,2*(U+V+3*W))
        pr=lo(p+r,U+W)
        d2=np.maximum(np.where(2*(U+W+2*V)<pr,pr,0),np.where(2*(V+W+2*U)<qr,qr,0))
        d2=np.maximum(d2,lo(z,z+3))
        a,e=calc(floor,d2,z,r,U*V*W,Lc,V<p,2*(p+q+3*r)>d1)
        second+=a
        extra+=e
    scale=1000*Q
    print('grid',R,'cap',cap,'scores',first,second,'of which new triples',extra,
          'total',first+second,'/',scale,'diagnostic',(first+second)/scale)
    return F(first+second,scale),F(extra,scale)
def logs(x):
    t=(x-1)/(x+1)
    assert 0<=t<1
    p=2*sum(t**(2*j+1)/(2*j+1) for j in range(36))
    return p,p+2*t**73/(73*(1-t*t))


def fourth(R,clipped=False):
    assert R==1400
    assert not clipped
    A=int(R*A0)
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
    for p in range(R//15,26*R//100 if clipped else A):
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
    print('grid',R,'fourth lower',tot,'diagnostic',(2*tot[0]+tot[1])/(2000*Q))
    return F(2*tot[0]+tot[1],2000*Q)



from math import gcd
from functools import lru_cache
Q=10**14
def hi(a,b):return (a+b-1)//b
@lru_cache(None)
def logbase(a,b):
    assert b<=a<=2*b
    u=a-b;v=a+b
    h=Q*u//v;t=0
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
def improve():
    R=28000
    def grid(l,h):return [(i,min(h,i+2)) for i in range(l,h,2)]
    pcap=int(R*A0); A=grid(18*R//100,2*R//7)
    B=grid(7*R//100,R//7)
    def x(t):return min(R-t,2*R-5*t) # 2 R x
    def lower(z,v):return 4*R*lo(z-2*v,2*v)//z
    def upper(z,v):return hi(4*R*up(z-2*v,2*v),z)
    accum=0;cells=0
    for t,T in A:
        for v,V in B:
            if 2*V>=t or T-v>=pcap or T>=2*R//7:continue
            y=max(8*R//7-2*t,R-t-v)
            yl=max(8*R//7-2*T,R-T-V)
            if y>=8*v or x(T)<=y or yl<=4*V:continue
            c=min(lower(x(T),v),lower(x(t),v))-upper(y,v)
            if c>0:
                accum+=c*(T-t)*(V-v)//(V*(T-v))
                cells+=1
    print('cells',cells,'second lift >=',accum/Q)
    return F(accum,Q)


def slope_check(K):
    from fractions import Fraction as F
    s=[]
    for i in range(K+1):
        x=F(i,K)
        t=x/(2+x)
        z=2*sum(t**(2*j+1)/(2*j+1) for j in range(20))+2*t**41/(41*(1-t*t))
        s.append(max(0,int((1-(3+x)/(2+x)*z)*1000)))
    assert s[0]==1000 and s[K]>0
    s.append(0)
    assert all(u>=v>=0 for u,v in zip(s,s[1:]))
    return [u-v for u,v in zip(s,s[1:])]
def lower(R,K):

    assert R%1400==0 and R<=14000
    Q=10**11
    scale=1000*Q
    f=slope_check(K)
    assert 4*R*Q*K<2**62 and R>=1400 and K<=160
    total=cnt=0
    t0=R*8//100; t1=int(R*A0)
    v0=R*7//100; v1=R//7
    w0=R*5//100
    assert t1*(v1+1)**2 < 2**62 and 20*R*Q < 2**62
    # v,w below are one-dimensional lists of pairs.
    v,w=np.meshgrid(np.arange(v0,v1+1,dtype=np.int64),np.arange(w0,v1,dtype=np.int64))
    good=w+1<v
    v=v[good]; w=w[good]
    V=v+1; W=w+1
    # theta is min((1+t)/2,1-3t/2), in units 1/(2R).
    def tl(t,T):return np.minimum(R+t,2*R-3*T)
    def th(t,T):return np.minimum(5*R//4,np.minimum(R+T,2*R-3*t))
    swap=tl(v+w,V+W)
    # subintervals with Y<=B pay zero; for B<Y<D tabulate weighted reciprocals
    # by w. The suffix Y>=D has common denominator D.
    I=np.arange(K+1,dtype=np.int64)
    E=(6*K+2*I[:,None])*np.maximum(1,np.arange(v1+2,dtype=np.int64))[None,:]
    p=np.cumsum(np.array(f,dtype=np.int64)); p=np.r_[0,p]
    r=np.r_[np.zeros((1,v1+2),dtype=np.int64),np.cumsum(((4*K*R*Q+E-1)//E)*np.array(f,dtype=np.int64)[:,None],axis=0)]
    assert 4*K*R*Q//(6*K)*1000<2**62
    for u in range(t0,t1):
        U=u+1
        base_lo=max(8*R//7,tl(u,U))
        base_hi=max(8*R//7,th(u,U))
        guard=(V<u)&(2*U+6*V<base_lo)
        old=np.maximum(base_hi,th(u+v,U+V))
        chosen=np.maximum(tl(u+w,U+W),np.where(4*U+2*V+2*W<swap,swap,0))
        S=u+v+w
        good=guard & (chosen>old) & (2*S+8*w>old)
        if not good.any(): continue
        B=K*old[good]-2*K*S[good]; D=K*chosen[good]-2*K*S[good]
        sw=w[good]
        assert (B>R//4).all() and (D>B).all() and (sw>=w0).all()
        # Bound < 80 Q per reciprocal and < 80000 Q per aggregate.
        assert 80000*Q < 2**62
        l=np.clip(B//(2*sw)-3*K+1,0,K+1)
        h=np.clip((D-1)//(2*sw)-3*K+1,0,K+1)
        gain=(p[-1]-p[l])*(4*K*R*Q//B)-(r[h,sw]-r[l,sw])-(p[-1]-p[h])*((4*K*R*Q+D-1)//D)
        gain=np.maximum(gain,0)
        mass=gain//(U*V[good]*W[good])
        assert len(mass)*int(mass.max()) < 2**62
        total+=int(mass.sum()); cnt+=len(mass)
    print('R',R,'cells',cnt,'lower',total,'scale',scale,'diagnostic',total/scale)
    return total,scale


def slopes(K):
    # Right endpoints s=2+2i/K. 1/(s-1)+1-log(s-1), log by positive rational series.
    c=[]
    for i in range(1,K+1):
        t=F(i,K+i)
        loghi=2*sum(t**(2*j+1)/(2*j+1) for j in range(18))+2*t**37/(37*(1-t*t))
        c.append((1+F(K,K+2*i)-loghi)*1000//1)
    c.append(0)
    assert c[0]<=2000
    assert all(a>=b for a,b in zip(c,c[1:]))
    return [a-b for a,b in zip(c,c[1:])]
def test(R,K=10):
    assert R%1400==0 and R<=4200 and 5<=K<=30
    Q=10**11
    scale=Q*1000
    prices=slopes(K)
    def tl(t,T):return np.minimum(R+t,2*R-3*T)
    def th(t,T):return np.minimum(5*R//4,np.minimum(R+T,2*R-3*t))
    total=cells=0
    # Lowercase and uppercase denote lower and upper cell edges in grid units.
    v,w,h=np.meshgrid(np.arange(R*7//100,R//7+1,dtype=np.int64),
                      np.arange(R*4//100,R//7,dtype=np.int64),
                      np.arange(R*3//100,R//7,dtype=np.int64))
    ok=(w+1<v)&(h+1<w)
    v=v[ok]; w=w[ok];h=h[ok]
    VV=v; WW=w; HH=h; top=2*(v+w+5*h); bot=2*(v+w+3*h+6)
    for u in range(R*8//100,int(R*A0)):
        U=u+1
        base_lo=max(8*R//7,tl(u,U))
        base_hi=max(8*R//7,th(u,U))
        # Cheap necessary conditions for a positive retained cell.
        pre=(VV+1<u)&(2*U+6*(VV+1)<base_lo)&(2*u+top>base_hi)&(2*u+bot<5*R//4)
        if not pre.any():continue
        v=VV[pre]; w=WW[pre]; h=HH[pre]
        V=v+1;W=w+1;H=h+1
        theta23=th(v+w,V+W); t234=tl(v+w+h,V+W+H)
        guard=(V<u)&(2*U+6*V<base_lo)
        old=np.maximum(base_hi,th(u+v,U+V))
        old=np.maximum(old,th(u+w,U+W))
        old=np.maximum(old,np.where(4*u+2*v+2*w<theta23,theta23,0))
        nxt=tl(u+h,U+H)
        nxt=np.where((2*(U+H+V+2*W)<nxt)&(2*(U+H+2*V)<nxt),nxt,0)
        nxt=np.maximum(nxt,np.where(2*(2*U+V+W+H)<t234,t234,0))
        for t,T,B in [(u+w+h,U+W+H,V),(u+v+h,U+V+H,W)]:
            c=tl(t,T)
            nxt=np.maximum(nxt,np.where(2*(T+2*B)<c,c,0))
        S=u+v+w+h
        T=U+V+W+H
        ok=guard & (nxt>old) & (nxt>2*(T+2*H)) & (old<2*(S+4*h))
        if not ok.any():continue
        # Work on only the selected cells.
        b=old[ok]-2*S[ok]
        d=nxt[ok]-2*S[ok]
        e=nxt[ok]-2*T[ok]
        a=h[ok];A=H[ok]
        b=np.maximum(b,4*a)
        assert (d>b).all() and (e>4*A).all() and (4*a>=R//10).all()
        assert 4*R*Q*K <2**62 and 40*Q*2000<2**62
        oldcost=4*R*Q//b
        oldcap=4*R*Q//(4*A)
        newcost=(4*R*Q+d-1)//d
        newcap=(4*R*Q+e-1)//e
        loss=np.minimum(oldcost-newcost,oldcap-newcap)
        gain=0
        for i,price in enumerate(prices,1):
            u1=4*(K+i)*a; u2=4*(K+i)*A
            L=np.minimum(oldcost-(4*R*Q*K+u1-1)//u1,oldcap-(4*R*Q*K+u2-1)//u2)
            gain+=price*np.maximum(0,np.minimum(loss,L))
        mass=gain//(U*V[ok]*W[ok]*A)
        assert len(mass)*int(mass.max())<2**62
        total+=int(mass.sum());cells+=len(mass)
    print(R,K,cells,total,scale,total/scale)
    return total,scale

def score(x):
    global A0
    A0=F(x)
    u23=run(3000,600)[0]
    u4=fourth(1400)
    l2=improve()
    l3=F(*lower(2800,64))
    l4=F(*test(1400,20))
    print('cap',A0,'U gain',float(u23+u4),'L gain',float(l2+l3+l4))
    return (u23+u4,l2+l3+l4)
if __name__=='__main__':
    assert __debug__
    x,y=score(F(1,6))
    assert x==F('.030438709633953') and y==F('.08871853282407')
    x,y=score('.18')
    assert x==F('.046163463704636') and y==F('.10847357958622')
    A0=F(1,7)
    u7=run(3000,600)[0]+fourth(1400)
    print('1/7 gain',float(u7))
    assert u7==F('.010287323139883')
