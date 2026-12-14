"""R96d. Two crossing assignments for an actual least-cofactor witness.
Integer / rational directed receipts, no externally supplied data.
"""
import sys,hashlib
from fractions import Fraction as F
import numpy as np
from boost96 import boost, M,A,B,ROWS,AL
assert __debug__
N=120000
L=10**7
H=10**11
def lg(b,e):
    # lower atanh sum; b,e integer array; 2e<=b<=4e.
    a=b-2*e
    assert (a>=0).all() and (a<=2*e).all()
    z=L*a//b
    ans=0
    for j in range(1,20,2):
        ans+=2*z//j
        z=(z*a*a)//(b*b)
    return ans
def witness(short=False):
    step=60 if short else 30
    width=24 if short else 12
    # t, u, v: step/N.  eps: width/N.  all interval placements strict.
    a=np.arange(N//40,134*N//1000,step,dtype=np.int64)
    b=np.arange(N//40,60*N//1000,step,dtype=np.int64)
    u,v=np.meshgrid(a,b)
    ok=(u>v)&(u+5*v>24*N//100) # unnecessary low corner
    u,v=u[ok],v[ok];U=u+step;V=v+step
    assert len(v)<65000
    def offer(y,Y):return np.minimum(N+y,2*N-3*Y)
    table={};full=dm=frac=0;pos=paid=joint=0
    digest=hashlib.sha256()
    for t in range(206*N//1000,228*N//1000,step):
        T=t+step
        w=(N-T)//6; hi=(N-t)//6
        assert 6*w==N-T and 6*hi==N-t
        DA=offer(t+v,T+V)
        sA=DA-2*(T+V)
        val=0
        for eps in range(width,360+1,width):
            r=w+eps-width; R=hi+eps
            assert 7*R<N
            DB=offer(r+u,R+U)
            # A alone; else use A and B at same D.
            old=(sA>2*R+4*U)
            D=np.where(old,DA,np.minimum(DA,DB))
            # units N for B0,E. units 2N for offered D.
            B0=2*hi-eps+width-u-v
            E=np.minimum(4*v,D//2-T-R-U-V)
            ok=(2*U<2*w-eps)&(D>N+T)&(B0<4*v)&(E>2*V)&(E>B0)
            # assertion of the three starting assignment guards
            assert ((3*sA[ok]>2*N)&(sA[ok]>4*R)).all()
            sub=ok&~old
            assert ((3*(D[sub]-2*(R+U[sub]))>2*N)&(R+2*U[sub]<=3*w)&
                    (4*T+2*U[sub]+2*V[sub]<D[sub])).all()
            x=np.maximum(B0[ok],2*v[ok]);y=E[ok]
            G=2*N*lg(y,V[ok])//y-(2*N*(lg(x,v[ok])+80)//x+1)
            assert (G<60*L).all()
            pay=np.maximum(0,G)*(H//L)*step**2//(U[ok]*V[ok])
            assert (pay<3*10**10).all()
            agg=int(pay.sum())
            poscredit=F(agg,H)-F(111*N*eps,10*(2*w-eps)**2)
            if poscredit>0:
                val+=int(poscredit*width*H/R)
                pos+=1;paid+=int((pay>0).sum())
                joint+=int(((pay>0)&~old[ok]).sum())
        # value in sigma_p units, rounded down at 1e-11
        row=val*(N-T)//N
        digest.update(('%d:%d\n'%(t,row)).encode('ascii'))
        if '--table' in sys.argv:print('witness',t,row)
        table[t]=row
        full+=F(row*step*N,H*T*(N-T))
        dm+=F(row*4*t*step,H*(N-t)*N)
        frac+=F(row,H)*4*AL*max(F(),min(F(T,N),F(71,321))-F(t,N))
    print('step,width,pos,paid,joint,digest',step,width,pos,paid,joint,digest.hexdigest())
    print('actual, DM, all paid',*map(float,(full,dm,frac)))
    if not short:
        assert digest.hexdigest()=='2f310d6ffe7626ae9a1117c44d45565a3b32601371ba0e16e0a43ff480178959'
        assert (pos,paid,joint)==(556,10709154,1816626)
        assert full>F('.00006053633264') and dm>F('.00001055470456')
    return table,[full,dm,frac]
def run(short):
    b,x=boost(1200 if short else M)
    a,y=witness(short)
    mass,dm,frac=[s+t for s,t in zip(x,y)]
    print('total',*map(float,(mass,dm,frac)))
    if not short:
        assert dm>F('.00003929463581') and frac>F('.00008215679000')
    for low in ['1.299035242081','1.298763057223']:
        upper=F(low)-dm
        print('DM upper / 1e12',-int((-upper)*10**12//1))
        for bill in ['3.85059995','3.810736939','3.812963778','3.815389952','3.820260035']:
            print('DM floor',bill,int((F(bill)-upper)*10**8))
    for low in ['.66913022357346','.66885842356613']:
        bill=F('3.85059995')-F(low)-F('.371881891')-F('.027775980544814')+frac
        print('LD31 high all paid',int(bill*10**8))
if __name__=='__main__':run('--short' in sys.argv)
