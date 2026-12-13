"""Exact affine checks for isolated-vertex.md; no analytic certification."""
from fractions import Fraction as F
from itertools import product
assert __debug__
def x(a): return F(str(a))
T=F(1859,3540); D=F(1,10**7)
def check():
    n=0
    # For 0<=d<=1e-7 and .525-10d <= s <= T-10d, plus the target point.
    for d,s in [(d,s) for d in [F(0),D] for s in (x('.525')-10*d,T-10*d)]+[(D,x('.52514'))]:
        G=4*s-2; b=(3*G-x('.2'))/30-3*d
        R=6*G-x('.6')+66*d
        assert b-R==x('23.6')*(T-s)-69*d and b-R>=167*d
        assert x('.099996')<=G<x('.100565')
        assert x('.00332')<b<x('.00340')
        assert G+x('.2013')<=x('.301865')<x('.306')-d
        assert 2-3*s-x('.1008')>x('.3237')
        assert 6*s-x('2.5')*x('.4685')+7*d<x('1.98')
        assert G+10*d<=2*x('.40060')-x('.6')-G-13*d
        assert R+d<2*x('.0018')
        for ga in map(x,('.4','.40060','.4685')):
            for du,dr,dg in product((0,d),repeat=3):
                u=x('.5')-ga-2*d+du;r=s-ga+d+dr;g=G+9*d+dg
                v,q=r-u,s-r
                H=2*s-1+ga-q; A=H+2*v; l=q-g
                assert l>x('.2994')
                assert q<=ga-d and q+2*r<x('.66')
                assert 2*v>=H+ga-q+2*d
                assert G+10*d<=ga-l<=G+12*d and A<=G+10*d and A+l-ga<=-d
                if ga>=x('.40060'):
                    assert A+3*(1-ga+A-l)/2-l-ga<=-5*d/2
                if ga<=x('.40060'):
                    assert 1-ga+3*A-3*l<=R
                    assert 2*A-l<-x('.098')
                    assert 2*l-2*A-d>x('.397')
                    assert 1-ga+A-l<=x('.2')+2*G+22*d
                    assert ga-l+A<x('.2012')
                n+=1
        U=[G-i*b for i in (2,4,8)]
        assert x('.022')<min(U) and sum(U)+3*d<x('.256')
        assert x('.397')-sum(U)-3*d>x('.13')
        last=x('.2')+2*G+22*d-sum(U)
        assert last==x('.2')-G+14*b+22*d
        assert G+10*d-last/2==8*b+44*d
        if s==x('.52514'):
            print('target: gain, loss, net',*[float(t) for t in [b,R,b-R]])
            print('first periods and fourth cap',*[float(t) for t in U+[last]])
    print('affine checks',n)
def vertex():
    n=0
    for p in (3,5,7,11,13,17,19,23,29,31,37):
        for a,b in product(range(1,p),repeat=2):
            u=[0,a,b,(a+b)%p]
            c=0 if (a+b)%p else a
            assert u.count(c)==1
            collisions={(c-x)%p for x in u}
            assert len(collisions)<=4
            for z in range(p):
                v=u+[(x+z)%p for x in u]
                assert (v.count(c)==1)==(z not in collisions)
                n+=1
    print('residue triples',n)
if __name__=='__main__':check();vertex()
