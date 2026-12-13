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
def run(A,L,U,B,R,weight):
    assert R%1000==0
    a,l,u,b=[F(n,1000) for n in (A,L,U,B)]
    q=F('.260'); z=F('.154')
    h=F(1,R)
    assert l>F('.35') and u<b<1-2*a and u<F('.4')
    assert F('.625')-l<2*z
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
        mass= min(logs((1-y-q)/q)[0],logs(x/(1-2*x))[0])/(1-x)
        if weight:
            end=min(q,1-2*y)
            mass+=weight*logs(end*(1-x-z)/(z*(1-x-end)))[0]/(1-x)
        amt=(lower-lowmark)*mass-F(rev,Q)
        assert amt>0,(x,float(amt))
        paid+=floor(Q*amt*h/y)
    out=F(paid,Q)
    print(A,L,U,B,R,'weight',weight,float(out))
    return out
if __name__=='__main__':
    assert __debug__
    v0=run(265,368,378,406,20000,0)
    v1=run(265,358,380,440,20000,F(1,2))
    assert v0>F('.00036376') and v1>F('.00285755')
    joint=((1+logs(F(147,53))[1])*F('3.09276')+F('.11410901')-v1)/2
    assert joint<F('3.179531')
    print('mean upper',float(joint))

