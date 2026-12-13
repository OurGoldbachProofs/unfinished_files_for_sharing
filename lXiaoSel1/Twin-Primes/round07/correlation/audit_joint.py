"""Independent red §3-4 replay + major arc constants. Rationals only."""
from fractions import Fraction as Q
from math import floor,ceil
from functools import lru_cache

def log(x):
    x=Q(x); assert 1<=x<=5
    y=(x-1)/(x+1)
    s=2*sum(y**j/j for j in range(1,103,2))
    return s,s+2*y**103/(103*(1-y*y))

@lru_cache(None)
def c3(a):
    # Integral of 2 atanh(t)/(1-t), 0 to v.
    v=(1-3*a)/(1-a)
    assert 0<=v<=Q(1,3)
    s=2*sum(v**(i+j+1)/(i*(i+j+1)) for i in range(1,49,2) for j in range(48))
    e=2*v*(v**49/(49*(1-v*v))/(1-v)+v/(1-v*v)*v**48/(1-v))
    return s,s+e

def fmt(x): return (floor(10**12*x),ceil(10**12*x))

def arc(a,b,d):
    z,w=log((1-a)/a);lo,hi=c3(a);l,r=c3(b)
    neg=(1+d)*w-(1-d)*(1+lo)
    assert neg<0
    return ((1+d)*z-(1-d)*(1+hi))*(1+r),neg*(1+l)

def main():
    for a,b,d,gate in [('.25','.30','0','.0155'),('.26','.29','.03','.00514')]:
        a,b,d=map(Q,(a,b,d))
        L=Q(7,2)*log(3)[0]-4*log(2)[1]-2*log(3*a/(2-5*a))[1]
        debit=(1+d)*L-Q(20,3)*c3(a)[1]-(1-d)*Q(10,3)*c3(b)[1]
        assert debit>Q(gate)
        z,w=arc(a,b,d)
        print(a,b,d,'force lower',fmt(debit)[0], 'arc',fmt(z)[0],fmt(w)[1],'minor allowed',fmt(debit-w)[0])
    for a,h,l,gate,Js,Ws in [('.30','.95','1.45','4.1233','3.60','.50'),('.32','.55','1.55','4.7184','4','.35')]:
        a,h,l=map(Q,(a,h,l))
        assert l*l>=Q(10,3)*max(0,2*l-Q('2.4'))
        assert h*h>=4*max(0,2*h-Q('2.4'))
        # Combine before rounding C_H; coefficient l^2-h^2 is nonnegative.
        CH=log((1-a)/a)[0]+c3(a)[0]
        debit=2*l*Q('2.70230')-l*l*Q('2.154884')+(l*l-h*h)*CH-20*(l-h)*c3(a)[1]
        assert debit>Q(gate)
        z,w=arc(a,a,0)
        assert Q(Js)+2*(l-h)*Q(Ws)<debit
        print(a,'force lower',fmt(debit)[0], 'arc',fmt(z)[0],fmt(w)[1],'minor allowed for J',Js,fmt((debit-Q(Js))/(2*(l-h))-w)[0])
if __name__=='__main__':
    print('Bounds times 10^12; major arc for theoretical major/minor split, not sampled values.')
    main()
