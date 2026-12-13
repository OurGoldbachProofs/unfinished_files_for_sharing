"""Exact checks for the widened rough mixed comparison. See joint540.md."""
from itertools import product
from fractions import Fraction as F
from math import factorial as fac
assert __debug__
T,a,b,eta,I,y0,dy,g=map(F,['.5399','.45985','.0802','.150','.38975','.3000','.000000002','.000011'])
ell=1-2*a
def up(t):return -(-t*10**12//1)
def logup(t):
    w=(t-1)/(t+1)
    assert 0<=w<F('.5')
    return 2*sum(w**i/i for i in range(1,100,2))+2*w**101/(1-w*w)
def Jtest():
    vals=[]
    for gamma,q,sv,su,sc in product([a-F('.000000001'),F('.498000001')],[T-dy,T+dy],[0,g],[0,g],[0,g]):
        h=2*T-1
        v=h/2+F('.000064')-sv
        u=F('.5')-gamma-F('.000024')-su
        C=2*h+F('.000197')-sc
        r=u+v; Q=q-r; d=Q-C
        V=2*v;H=Q+2*r-(1-gamma)
        m=1-gamma+H+V-d
        assert d>F('.2997') and C>F('.159') and u>F('.0019') and v>F('.0399')
        assert F('.3474')-F('.057')<F('.298')
        assert gamma>F('.3474')+F('.1124') and C>F('.0985')
        vals.append([gamma-Q,q-gamma,F('.55')-q,F('.64')-Q-2*r,H,
              V-H-(gamma-Q),gamma-H-V-d,gamma-H-V-m/2,gamma-H-V-3*m/2+d])
    worst=[min(r) for r in zip(*vals)]
    assert min(worst)>F('.000017')
    print('joint case vertices',len(vals),'worst 1e-12',*[v*10**12//1 for v in worst])
    vals=[]
    for gamma,q,e in product([F('.497999999'),F('.500000001')],[T-dy,T+dy],[0,g]):
        r=T-gamma+F('.00015')-e;Q=q-r
        vals.append([min(gamma,1-gamma)-Q,q-gamma,F('.55')-q,Q+2*r+gamma-1,2-F('2.5')*q-F('3.5')*r-gamma])
    worst=[min(r) for r in zip(*vals)]
    print('balanced case vertices',len(vals),'worst 1e-12',*[v*10**12//1 for v in worst])
    assert min(worst)>F('.00013')
def test():
    w=(T-F('.5'))/2+F('.00000005')
    assert T+dy+a<F('.9998') and F('.54')+a<1 and T+dy<F('.54')
    assert F('.25')+7*w+2*g<I<a
    assert T-F('.49999')<4500*F('.000009')
    assert F('.5211')<T and F('.5184')<T
    assert b<ell and F('.08')<b and 12*b<1<13*b
    assert eta<2*b<2*ell
    assert eta<1-3*a/2 and 2*(1-a-I)>y0
    assert eta-ell<F('.06971')
    rho=F('.06971')
    for q in [T-dy,T+dy]:
        lo=4*q-2+2*rho+F('.0003')
        hi=2-3*q-rho-F('.0003')
        assert lo<F('.305')-g<F('.305')<hi
        print('elementary 3-switch interval',lo,hi)

    assert a-4*F('.04')>4*F('.070')
    assert T+dy+F('.36')<1
    ps=[];cent=[]
    for q,s,t in product([T-dy,T+dy],[F('.275')-g,F('.275')],[F(0),F('.07771')]):
        u=q-s;k=1+u-2*q-t;m=u-s
        assert u>6*t/7
        v=[2*t-k-2*m,2*t-s-2*m,t-k-m,2*t-k-m+(k-u)/2]
        for j in [t,2*t-u/3+(g-6*t/7)/3]:
            v.extend([j+(s-2*k)/3,j+(k+u-s)/3])
        ps.extend(q-F(1,2)-s/4+(2*t+z+r)/12 for z,r in product([F(0),2*t-s],v))
        cent.extend([(t+3*q+s)/2-1,t+3*q/2-1])
    print('sixth and central worst',len(ps),up(max(ps)),up(max(cent)))
    assert max(ps)<-F('.00671') and max(cent)<-F('.01379')
def price(y):
    cost=max(F(0),y-3*b)*logup(eta/b)**3/6
    assert y0==2*eta
    cost+=y*logup(y/eta)-y+eta
    return y-cost
if __name__=='__main__':
    Jtest()
    test()
    for y in ['.214','.240','.270','.295','.320','.344']:
        print('ordinary mass lower',y,price(F(y))*10**12//1)
    print('last grid',T*8192//F('.296'))
