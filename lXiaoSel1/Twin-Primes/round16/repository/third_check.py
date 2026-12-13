"""R16 directed lower bound for the incremental three-mark sieve gain.
Pure signed integer comparisons; numpy is used only to batch integer operations."""
import numpy as np
def slope_check():
    # s=m/5; log(s-2)=2 atanh t, t=(m-15)/(m-5)<=1/3.
    from fractions import Fraction as F
    C=(1000,730,522,349,200,75,0)
    for i in range(6):
        m=15+i
        t=F(m-15,m-5)
        z=2*sum(t**(2*j+1)/(2*j+1) for j in range(15))+2*t**31/(31*(1-t*t))
        assert 1-F(m,m-5)*z >= F(C[i],1000)
    return [C[i]-C[i+1] for i in range(6)]
def lower(R):
    assert R%1400==0 and R<=7000
    Q=10**13
    scale=1000*Q
    f=slope_check()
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
        B=5*old[good]-10*S[good]; D=5*chosen[good]-10*S[good]
        sw=w[good]
        assert (B>R//4).all() and (D>B).all() and (sw>=w0).all()
        # Bound < 80 Q per reciprocal and < 80000 Q per aggregate.
        assert 80000*Q < 2**62
        gain=0
        for i,c in enumerate(f):
            Y=np.minimum(D,(30+2*i)*sw)
            gain+=c*np.maximum(20*R*Q//B-(20*R*Q+Y-1)//Y,0)
        mass=gain//(U*V[good]*W[good])
        assert len(mass)*int(mass.max()) < 2**62
        total+=int(mass.sum()); cnt+=len(mass)
    print('R',R,'cells',cnt,'lower',total,'scale',scale,'diagnostic',total/scale)
    return total,scale
if __name__=='__main__':
    lower(1400)
    t,s=lower(2800)
    assert 100000000*t>5411896*s

