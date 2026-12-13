"""R17 nonnegative product refunds; only integer arithmetic in certificates."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np

@lru_cache(None)
def loglo(x):
    z=(x-1)/(x+1)
    assert 0<=z<F(2,3)
    return 2*sum(z**(2*j+1)/(2*j+1) for j in range(20))
def profile():
    values=[]
    for i in range(21,41):
        s=F(i,10); x=s-1; z=(x-1)/(x+1)
        hi=loglo(x)+2*z**41/(41*(1-z*z))
        assert 0<hi<s/(s-1)
        values.append(int(10000*(s/(s-1)-hi)))
    values.append(0)
    return [(i,values[i-21]-values[i-20]) for i in range(21,41)]
def run(R=2000):
    assert 1000<=R<=3000 and R%500==0
    # m-selected axes on grid 1/R. Least prime of n on grid 1/T.
    T=6000
    assert T%200==0
    scale=10**8
    A=154*R//1000;B=260*R//1000
    assert 3*A>B and 3*B<R and R-3*B>A
    # F - R15 cost of a chosen triple, including remaining-axis mass.
    def mass(l):
        h=l+3
        def J(c,d): # d is twice the limiting upper endpoint
            if d<=2*c:return F(0)
            return R*loglo(F(d*(h-c),c*(2*h-d)))/h
        P=F(R,h) if l>B else F(R,2*h)
        if l>2*A:P+=(3*J(A,l)+2*J(A,min(2*l-2*B,l))+5*J(B,l))/10
        if l>3*A:P+=F(27*R*(l-3*A)**2,60*h**3)
        return int(scale*P)
    massgrid=np.zeros(R+1,dtype=np.int64)
    for l in range(R-3*B,R-3*A+1):massgrid[l]=mass(l)
    assert massgrid.max()<10*scale
    # c >= .6 from a single or grouped SW axis; x=.154.. .26, or s>=.22
    # reserved for the tilted route R(x+v). Group endpoints 1/200.
    L=np.arange(3*R,25*R//8+1,dtype=np.int64) # c on grid 1/(5R)
    axes=np.arange(A,280*R//1000+1,dtype=np.int64)
    N=len(L); P=profile()
    G=[]
    Q=10**9
    # total levels in units 1/(5*R*T)
    for g in range(24,42):
        z=np.arange(g*T//200,(g+1)*T//200,dtype=np.int64)
        B0=5*R*np.maximum(3*T//5,3*(z+1))
        ax=axes[:,None]
        d=np.minimum(5*(R-ax-1)*T-5*R*(z+1), (2*R+3*ax)*T+3*R*z)
        D=np.vstack([L[:,None]*T+z*0,d])
        old=B0-5*R*z
        new=D-5*R*z
        assert old.min()>0 and new.min()>0
        gain=np.zeros_like(D)
        assert 100*R*T*Q<2**63-10**10
        for i,k in P:
            h=np.minimum(10*new,5*R*i*z)
            delta=10*R*T*Q//old-(100*R*T*Q+h-1)//h
            gain+=k*np.maximum(0,delta)
        assert gain.max()<10**16
        v=(gain//(z+1)).sum(axis=1)//(10000*Q//scale)
        G.append(v)
    G=np.array(G).T
    assert G.max()<scale
    print('direct .625 gain >=',G[-len(axes)-1].sum()/scale,
          'tilted at .16 >=',G[N+160*R//1000-A].sum()/scale)
    def rho(l,h):
        return np.minimum(5*R-5*h,2*R+3*l)
    i,j=np.triu_indices(B-A)
    y0=i+A;z0=j+A
    val=0; slot3=0; prime=0; comp=0; total=0
    for x in range(A,B):
        keep=y0>=x
        y=y0[keep];z=z0[keep]
        s=R-x-y-z-3
        mult=np.where(x==z,1,np.where((x==y)|(y==z),3,6))
        den=6*(x+1)*(y+1)*(z+1)
        M=massgrid[s]
        best=rho(s,s+3)
        for k in (x+y,x+z,y+z):best=np.maximum(best,rho(k,k+2))
        default=G[np.maximum(0,best-3*R)]
        alt=np.maximum(G[N+x-A],np.maximum(G[N+y-A],G[N+z-A]))
        ok=(s+3<=280*R//1000)
        if ok.any():
            k=s[ok]
            # Whole residual block s ranges over three cells.
            alt[ok]=np.maximum(alt[ok],np.minimum(G[N+k-A],np.minimum(G[N+k+1-A],G[N+k+2-A])))
        combined=np.maximum(alt,default)
        base_c=np.maximum(3*R,best)
        full=(10*scale//3)-(10*R*scale+base_c-1)//base_c
        full=np.maximum(full,default.sum(axis=1))
        bump=np.maximum(0,combined.sum(axis=1)-full)
        def amt(gain):
            a=gain.sum(axis=1)
            assert 10*int(M.max())*int(a.max())<2**62
            q=(mult*M*a)//den
            assert len(q)*int(q.max())<2**62
            return int(q.sum())
        val+=amt((full+bump)[:,None])
        slot3+=amt(bump[:,None])
        prime+=amt(combined[:,:16])
        comp+=amt(combined[:,16:])
        total+=int((mult*M*10**6//den).sum())
    print('R',R,'mass >=',total/(10**6*scale))
    print('SAVING_E >=',val,'units 1/',scale**2,'cap save >=',val/(2*scale**2))
    print('exclusive over fixed axis',slot3/scale**2,'all-dynamic (different plan): below .20',prime/scale**2,
          'actual composites beyond .20',comp/scale**2)
    old=F(324692851714390,10**14)-F(62299609820544,2*10**15)
    cap=old-F(val,2*scale**2)
    print('cap <=',float(cap))
    assert cap<F(321264,100000)
    assert val>62808*10**9 and slot3>14465*10**9 and comp>4238*10**9
if __name__=='__main__':
    assert __debug__
    run()

