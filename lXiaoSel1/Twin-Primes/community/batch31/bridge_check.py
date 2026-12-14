"""Rational lower receipts for simultaneous primary and secondary marks.
Only Python integers, fractions and signed int64 for the proof; floats display.
Run py -3 -B bridge_check.py with NumPy. The distribution lemmas are inputs.
"""
from math import factorial
import numpy as np
assert __debug__
from fractions import Fraction as F
K=F("3.243310")
AL=F(83,100)
Scale=10**6
def lg(b,e):
    # b>=2e, b<=4e, log((b-e)/e)
    a=b-2*e
    assert (a>=0).all() and (b<=4*e).all()
    z=(a*Scale)//b
    ans=0
    for j in range(1,18,2):
        ans+=2*z//j
        z=(z*a*a)//(b*b)
    return ans
def gain(E,B,u,N):
    ok=(E>2*(u+1))&(B<4*u)
    b=np.maximum(B,2*u)
    e=np.minimum(E,4*u)
    e=np.maximum(e,2*(u+1)); b=np.minimum(b,4*u)
    g=(2*N*lg(e,u+1)//e)-(2*N*(lg(b,u)+100)//b+1)
    return np.where(ok,np.maximum(g,0),0)
def offer(t,n,e=0,f=0,N=0):
    U=t+n
    D=np.minimum(N+t,2*N-3*U)
    S=D-2*U
    return np.where((3*S>2*N)&(S>4*e)&(S>2*e+4*f), D,0)
def price(k,N,cut=3):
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
    tot=low=inc=0
    for i in range(169*N//1000,206*N//1000):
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
        penalty=np.where(6*U>N-T-6*cut*N//1000,800*U,0)
        fee=(332*(N-T)-penalty)
        assert (fee>0).all()
        rows+=int((g>0).sum())
        z=g*100000000//norm
        a=int(z.sum())*332*(N-T); b=sum(int(z[u==j].sum())*800*(int(j)+1) for j in np.unique(u[penalty>0]))
        # J0 lies below the belt; multiply only the fixed t charge.
        inc+=int(z[4*T+3*U<N].sum())*332*(N-T)
        tot+=a;low+=b
    f=F(1,100*N**2*Scale*10**8)
    print("G",k,N,rows,*("%.14f"%x for x in (f*tot,f*low,f*(tot-low),f*inc)))
    return f*(tot-low),f*inc
def loglo(x):
    y=(x-1)/(x+1);assert 0<=y<F(1,2)
    return 2*sum(y**j/j for j in range(1,80,2))
def bill():
    a,b,delta=map(F,('.169','.206','.003'))
    r=4/K-1
    e=sum(r**j/factorial(j) for j in range(24))+r**24/factorial(24)/(1-r/25)
    assert 0<r<1 and e<1/(1-2*a) and e<(1-2*b)/b
    assert 1-b/(2*(1-b))-(1-a)*r**2/(8*a)>AL
    assert 1-2/(7*AL*(1-b))>F('.56')
    w=lambda t:(1-t)/6
    assert (1-4*a)/3<w(b)-delta
    J=16*(b-a)-2*(4-K)*(loglo((1-a)/(1-b))-(b-a))-2*K*(r-2*(e-1)/(e+1))*(loglo(b/a)-(b-a))
    fee=12*delta**2*(b-a)/(w(b)-delta)**2
    ordlo=8*(b-a)*(a-w(a)+delta)/(1-a-w(b)+delta)
    print("J upper, fee upper, ordinary belt lower",*(float(x) for x in (J,fee,ordlo)))
    gains,inc=zip(*(price(k,N,3) for k,N in [(1,4000),(2,3000),(3,1000)]))
    W=F('.56')*F('.00022187')
    hi=J+fee-sum(gains)-W
    print("joint upper, signed surplus",float(hi),float(inc[1]+inc[2]))
    assert J<F('.577967060') and fee<F('.000238894') and ordlo>F('.01413206')
    assert hi<F('.56709459') and inc[1]+inc[2]>F('.00037241')
    assert all(x>F(y) for x,y in zip(gains,('.0003340469','.0072286247','.0034244469')))
    for floor in (F('3.85059995'), F('3.80391223')):
        show=lambda p: str((p*10**8)//1)
        L=tuple(show(floor-F('.56709459')-F(z)) for z in ('.669130224','.668858424'))
        print("R96a after directed 1e-8 lower rounding:",L)
        assert L=={F('3.85059995'):("261437513","261464693"),F('3.80391223'):("256768741","256795921")}[floor]
if __name__=='__main__':bill()
