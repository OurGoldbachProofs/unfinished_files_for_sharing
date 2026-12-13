"""Integer fourth-letter refund. All claims use signed int64 batches and Python integers."""
import numpy as np
from fractions import Fraction as F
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
    for u in range(R*8//100,R*265//1000):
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
if __name__=='__main__':
    t,s=test(1400,20)
    assert 100000*t>1432*s

