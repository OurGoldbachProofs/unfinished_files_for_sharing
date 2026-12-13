"""Exact finite tests for pole-lines.md. No asymptotic or sheaf verification."""
from fractions import Fraction as F
from itertools import product
from math import gcd
assert __debug__
def x(a):return F(str(a))
D=F(1,10**7);T=F(457,870)
def check():
    n=0
    for d,s in [(d,s) for d in [F(0),D] for s in (x('.525')-10*d,T-10*d)]+[(D,x('.52528'))]:
        G=4*s-2;b=(3*G-x('.2'))/15-3*d; R=6*G-x('.6')+66*d
        assert b-R==x('23.2')*(T-s)-69*d and b-R>=163*d
        assert x('.099996')<=G<x('.101150')
        assert x('.00665')<b<x('.00690')
        assert G+x('.2013')<x('.30245')<x('.306')-d
        assert 2-3*s-x('.1008')>x('.32333')
        assert 6*s-x('2.5')*x('.4685')+7*d<x('1.981')
        assert G+10*d<=2*x('.4013')-x('.6')-G-13*d
        assert R+d<2*x('.0036')
        for ga in map(x,('.4','.4013','.4685')):
            for du,dr,dg in product((0,d),repeat=3):
                u=x('.5')-ga-2*d+du;r=s-ga+d+dr;g=G+9*d+dg
                v,q=r-u,s-r
                H=2*s-1+ga-q;A=H+2*v;l=q-g
                assert l>x('.2988')
                assert q<=ga-d and q+2*r<x('.66')
                assert 2*v>=H+ga-q+2*d
                assert G+10*d<=ga-l<=G+12*d and A<=G+10*d and A+l-ga<=-d
                if ga>=x('.4013'):
                    assert A+3*(1-ga+A-l)/2-l-ga<=-5*d/2
                if ga<=x('.4013'):
                    assert A-6*d>x('.099')
                    assert 1-ga+3*A-3*l<=R
                    assert 2*A-l<-x('.096')
                    assert 2*l-2*A-d>x('.395')
                    assert 1-ga+A-l<=x('.2')+2*G+22*d<x('.40231')
                    assert ga-l+A<x('.2024')
                n+=1
        U=[G-i*b for i in (1,2,4)]
        assert x('.034')<min(U) and sum(U)+3*d<x('.257')
        assert x('.395')-sum(U)-3*d>x('.138')
        last=x('.2')+2*G+22*d-sum(U)
        assert last==x('.2')-G+7*b+22*d
        assert 2*(G+10*d)-last==8*b+43*d
        assert 8*b<x('.0552')<x('.056')
        assert x('.395')-3*(x('.069')+d)>x('.187')
        assert x('.40231')-3*x('.069')<x('.19532')
        assert G+x('.027')>x('.12699') and x('.12699')-x('.069')-d>x('.0579')
        assert 2*x('.12699')-x('.19532')==x('.05866')>8*b
        if s==x('.52528'):
            print('target: gain, loss, net',*[float(t) for t in [b,R,b-R]])
            print('first periods and fourth cap',*[float(t) for t in U+[last]])
    print('affine checks',n)
def check_local():
    n=0;algebra=0
    # q_i*(u' r_i-u s_i) agrees with minus (b-a) times common unit.
    for p in [3,5,7,11]:
        for u,v in product(range(1,p),repeat=2):
            z=pow(u*v,-1,p)
            for r,s in product(range(-2,3),repeat=2):
                assert (r*pow(u,-1,p)-s*pow(v,-1,p)-z*(v*r-u*s))%p==0
                algebra+=1
        for a,b,c in product(range(p),repeat=3):
            if a==0 or b==0:continue
            t=0 if (a+b)%p else a
            quad=[0,a,b,(a+b)%p]
            if t not in [(u+c)%p for u in quad]:continue
            assert any((c-i*a-j*b)%p==0 for i,j in product(range(-1,2),repeat=2))
            n+=1
    print('line algebra',algebra,'collision cases',n)
def check_count():
    # All nonzero shift pairs in [-1,1]^2, all unit denominator pairs
    # from [2,10), and all assignments of a forced line over p=3,5,7.
    mods=[3,5,7]; m=105; units=[u for u in range(2,10) if gcd(u,m)==1]
    B=[a for a in product(range(-1,2),repeat=2) if a!=(0,0)]
    periods=[11,13,17]; total=wild=0
    for vec in product(B,repeat=3):
        v=[(a*q,b*q) for q,(a,b) in zip(periods,vec)]
        for u,w in product(units,repeat=2):
            ds=[1]*4
            for p in mods:
                a,b,c=[(w*r-u*s)%p for r,s in v]
                if not a: i=1; R,S=v[0]
                elif not b: i=2; R,S=v[1]
                else:
                    t=0 if (a+b)%p else a
                    pq=[0,a,b,(a+b)%p]
                    if t not in [(j+c)%p for j in pq]:continue
                    h,k=next((h,k) for h,k in product(range(-1,2),repeat=2) if (c-h*a-k*b)%p==0)
                    R,S=(v[2][j]-h*v[0][j]-k*v[1][j] for j in (0,1))
                    i=3
                assert (w*R-u*S)%p==0
                if R%p:
                    assert S%p and w%p==u*S*pow(R,-1,p)%p
                    ds[0]*=p
                else:
                    assert S%p==0
                    ds[i]*=p
                    if i==3:wild+=1
            assert ds[1]==ds[2]==1
            total+=1
    print('vector and denominator assignments',total,'forced third incidences',wild)
if __name__=='__main__':
    check();check_local();check_count()
