"""R21 guaranteed lower for a union of two output types, reflected separately."""
from fractions import Fraction as F
from functools import lru_cache
@lru_cache(None)
def logs(x):
    z=(x-1)/(x+1)
    assert 0<=z<F(1,2)
    s=2*sum(z**(2*k+1)/(2*k+1) for k in range(22))
    return s,s+2*z**45/(45*(1-z*z))
def d(x): return min(1-x,(2+3*x)/5)
def gl(x,a):
    return logs((1-x-a)/a)[0]/(1-x)
def gu(x,a):
    return logs((1-x-a)/a)[1]/(1-x)
def ceil(x):return -((-x.numerator)//x.denominator)
def floor(x):return x.numerator//x.denominator
def run(A,L,U,B,R):
    assert R%1000==0
    a,l,u,b=[F(n,1000) for n in (A,L,U,B)]
    q=F('.265')
    h=F(1,R)
    assert l>F('.3675') and u<b<1-2*a and 2*l+q>1
    assert 2*a<min(d(l),d(u)) and max(d(l),d(u),F('.625'))<4*a
    assert l+3*a>1
    I=[F(i,R) for i in range(int(l*R),int(u*R))]
    Q=10**14
    J=[F(j,R) for j in range(int(l*R),int(b*R))]
    flux={int(v*R):ceil(Q*2*h*(b-v)/(3*b-1)*gu(v,a)/v) for v in J}
    # d(v) rounded down on each subcell; measured in 5R units.
    D={i:min(5*R-5*(i+1),2*R+3*i) for i in flux}
    paid=0
    for x in I:
        y=x+h
        delta=min(d(x),d(y))
        lower=2/delta*logs((delta-a)/a)[0]
        lowmark=2/(delta*(3*b-1))*(b*logs(y/a)[1]-(delta-b)*logs((delta-a)/(delta-y))[0])
        assert lower>lowmark
        # The two high-strip alternatives are NOT added. This uses the reverse one.
        ir=int(x*R)
        rev=sum((flux[k]*5*R+D[k]-5*(ir+1)-1)//(D[k]-5*(ir+1))
                for k in range(ir,int(b*R)))
        amt=(lower-lowmark)*gl(y,q)-F(rev,Q)
        assert amt>0,(x,float(amt))
        paid+=floor(Q*amt*h/y)
    out=F(paid,Q)
    print(A,L,U,B,R,float(out),float(F('.73654')*out))
    return out
if __name__=='__main__':
    assert __debug__
    res=run(265,368,378,403,20000)
    assert res>F('.00027510') and F('.73654')*res>F('.00020262')

