"""R22. Certified cost change, replacing a whole price bucket at a time."""
import numpy as np
from fractions import Fraction as F
old=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1213146298,17814833360,56609211884,103410305370,207236162624,497489555956,1115489246292,2209964531262,3592167764458,4431451326268,5204153224954,6093873708870,7037789159218,7137908743965,4238680670961,4285353350610,4306965831058,4295298692234,4228656232208,4089716502265,3810448658435,2964477698672,1639183136222,914505117708,489616876646,141856852505,17735963577,325404083,0,0,0,0,0,0,0]
def profile(V=6000):
    # v=i/V, level units 1/(10V), scaled log Q and score R.
    Q=10**9
    R=10**12
    assert V==6000
    assert 2*Q*(5*V)**2<2**63
    i=np.arange(V//8,26*V//100,dtype=np.int64)
    c=10*np.minimum(i,154*V//1000)
    d0=np.maximum(6*V,np.minimum(5*V+5*(i+1),10*V-15*i))
    D=np.arange(6*V,25*V//4+1,dtype=np.int64)[:,None]
    z=D-10*i
    assert np.all(z<=4*c) and np.all(z>=2*c) and np.all(z<=5*V)
    x=z-2*c
    h=Q*x//z
    total=0
    for j in range(22):
        total=total+2*h//(2*j+1)
        h=h*(x*x)//(z*z)
    assert 20*V*(2*Q+128)<2**63
    low=20*V*total//z
    high=(20*V*(total+128)+z-1)//z
    delta=np.maximum(0,low-high[d0-6*V,np.arange(len(i))])
    weight=1+(i<154*V//1000).astype(np.int64)
    assert (delta<10*Q).all()
    # harmonic v mesh, cutoff prices; table entries are in units of 1/(2*R).
    values=delta*weight*(R//Q)//(i+1)
    return i,values
def calc(U=2000,variant=0):
    V=6000; assert U in [1000,2000,3000,6000]
    cols,score=profile(V)
    assert len(old)==52
    assert variant in (0,1)
    end=U//4 if not variant else U*26//100
    u,r=np.meshgrid(np.arange(U//8,end,dtype=np.int64),np.arange(U//10,end,dtype=np.int64))
    t=np.maximum(6*U//5-2*u,np.minimum(U-u,2*U-5*u))
    ok=(7*u>U)&(r+1<u)&(32*r>5*t) if not variant else (85*u>12*U)&(r+1<u)&(26*r>4*t)
    u,r=u[ok],r[ok]
    x,y=u*(V//U),r*(V//U)
    w=V//U
    def level(m,h):
        return np.minimum(4*V+6*m,10*V-10*(m+h))
    static=level(x+y,2*w)
    den=2*(u+1)*(r+1)**2
    assert (den>0).all() and len(u)<500000 and len(u)>0
    paid=0
    accum=np.zeros(len(u),dtype=np.int64)
    for j in range(25,52):
        idx=np.flatnonzero(cols//(V//200)==j)
        i=cols[idx]
        J=np.maximum(level(x[:,None]+i,w+1),level(y[:,None]+i,w+1))
        J=np.maximum(J,static[:,None])
        J=np.maximum(J,6*V)
        assert J.max()<=25*V//4
        new=score[J-6*V,idx].sum(axis=1)
        assert new.max()<2*10**12
        change=np.maximum(new*1000-old[j],0)
        accum+=change
        paid+=sum(map(int,change*U//den))
    assert accum.max()<10**15
    # alternative sum on each input cell, taking the floor after summing buckets
    total=sum(map(int,accum*U//den))
    # w(s) >= (floor(N*s_min)*w(floor(N*s_min)/N)/N)/s_max
    N=20000; scale=10**8
    past=np.zeros(8*N+1,dtype=np.int64)
    past[N:2*N+1]=scale
    for j in range(N+1,7*N+1):
        past[j+N]=past[j+N-1]+past[j-1]//j
    ix=N*(U-u-r-2)//(r+1)
    assert ix.min()>=N and ix.max()<=8*N and int(past.max())<8*scale
    low=np.maximum(scale//2,past[ix]*r//(U-u-r))
    extra=sum(int(c)*U*2*int(m)//(int(d)*scale) for c,m,d in zip(accum,low,den))
    assert extra>=total
    out=F(extra,2*10**15)
    assert paid<=total
    print("mesh",U,len(u),"mass lower",float((U/den).sum()),"raw",extra,"gain",float(out))
    return out
if __name__=='__main__':
    assert __debug__
    assert calc(6000)==F(25362824446634,2*10**15)
    assert calc(6000,1)==F(29350888569747,2*10**15)
