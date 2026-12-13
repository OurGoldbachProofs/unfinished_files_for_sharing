"""R16 directed lower bound for the incremental three-mark sieve gain.
Pure signed integer comparisons; numpy is used only to batch integer operations."""
import numpy as np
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
    t0=R*8//100; t1=R*265//1000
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
if __name__=='__main__':
    t,s=lower(11200,128)
    assert t*10**6>58500*s



