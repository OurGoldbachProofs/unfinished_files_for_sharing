"""LD49. Exact rational brackets, no assumption that a parity threshold is met."""
from fractions import Fraction as Q
from math import factorial as fact
b,K,H=Q('.265'),Q('3.243310'),Q(1,2)
m0,m1=Q('.6001'),Q('.6094')
def solve(m,a,t=0):
    # m-t is the adversarial mass.  Lower/upper endpoint pairs remain exact.
    v=(m-t)/K
    assert 0<=v<Q(1,5)
    elo=sum(v**j/fact(j) for j in range(31))
    ehi=elo+2*v**31/fact(31)
    d,D=(b*e/(1-b+b*e) for e in (elo,ehi))
    assert b<=d<=D<Q('.304')<a<=H
    p,P=(x*(1-x) for x in (d,D))
    f,F=(1/(1-b)+b*b*(2*v+1/b-1/x+1/(1-x)-1/(1-b)) for x in (d,D))
    y,Y=p*f,P*F
    g,G=(1-2*D)*f+b*b/P,(1-2*d)*F+b*b/p
    r,R=y/G-D,Y/g-d
    assert r<=R and R-r<Q('1e-38')
    sl,sh=(K*(1-H/(a+x)) for x in (r,R))
    zl,zh=(d+r)/(a+R),(D+R)/(a+r)
    assert 0<zl<=zh<1
    # alpha(a,m,t) = liminf U floor at B=t; affine extension charges (1+z²)(B-t).
    return (d,D),(H-R,H-r),(zl,zh),(sl-t,sh-t)
def bound(ab,n=12):
    x,y=ab
    z=x*10**n//1
    assert z<=x*10**n<=y*10**n<=z+1
    return z
def root(m,a):
    lo,hi=Q(0),m
    for _ in range(85):
        t=(lo+hi)/2
        v,V=solve(m,a,t)[-1]
        if v>0: lo=t
        else:
            assert V<0
            hi=t
    return lo,hi
if __name__=='__main__':
    for m in (m0,m1):
        for idx,a in enumerate(map(Q, ('.4662','.467','.48','.49','.50'))):
            d,c,z,s=solve(m,a)
            if not idx: print('mass',m,'end*, critical*',bound(d),bound(c))
            print('a',a,'z*, sigma*, root*',bound(z),bound(s),bound(root(m,a)) if s[0]>0 else 'none')
    # Finite mixed-difference check of the specific singleton-core diagnosis.
    for r in range(3,14):
        # integers: first mark 320, half-total 480, residual ramp width 40.
        ys=[2]*r+[39,640-39-2*r]
        assert sum(ys)==640 and max(ys)>40
        val=sum((-1)**mask.bit_count()*max(0,40-sum(y for i,y in enumerate(ys) if mask>>i&1)) for mask in range(1<<len(ys)))
        assert val==-1
    print('all 11 singleton-core signed ramp collisions exact')
