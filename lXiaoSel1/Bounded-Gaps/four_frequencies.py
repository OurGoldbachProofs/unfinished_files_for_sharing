"""Finite checks for four-frequencies.md (not an analytic/sheaf proof).
Pure stdlib, checked rational affine corners, integral cyclotomic sums."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from functools import lru_cache
assert __debug__
def x(t):return F(str(t))
D=x('0.00000001')
b=x('.00841')
def scales():
    n=0
    for s in map(x,('.52528','.52535')):
        G=4*s-2; b0=(3*G-x('.2'))/15-3*D
        R=6*G-x('.6')+66*D
        assert x('.10112')<=G<=x('.1014')
        assert R<x('.008401')<b and R-b0<x('.0016')
        assert G+x('.2013')<x('.30271')<x('.306')-D
        assert 2-3*s-x('.1008')>x('.3231')
        assert 6*s-F(5,2)*x('.4685')+7*D<x('1.981')
        assert G+10*D<=2*x('.4015')-x('.6')-G-13*D
        assert (R+D)/2<x('.0043') and 8*b0<x('.056')
        assert R+2*(x('.056')+x('.026')+x('.009')-x('.10111'))<0
        assert R+2*(x('.068')+x('.026')+x('.0016')-x('.10111'))<0
        assert G+x('.026')-x('.093')-D>x('.034')>4*b
        assert x('.3943')-2*(x('.093')+D)>x('.2082')
        assert x('.40281')-2*x('.093')==x('.21681')
        assert 2*(G+x('.026'))-x('.21681')>4*b
        assert x('.3943')-3*G+7*b0-3*D>x('.138')>16*b0
        assert 3*G-x('.2')-7*b0-2*D>8*b0
        assert x('.40127')-3*(G+x('.005'))+7*b-3*D>x('.1409')>16*b
        assert 3*G-x('.2')+x('.025')-7*b-2*D>8*b
        assert 8*b<x('.068') and x('.035')<G-4*b
        assert x('.40127')-3*G+7*b-3*D>x('.1559')
        assert x('.2')-G+7*b+22*D<x('.15776')
        assert G+12*D+x('.005')<x('.10641')
        assert x('.40281')+x('.005')+x('.0008')+x('.0016')-x('.29859')<x('.1117')
        assert x('.1559')-x('.1117')==x('.0442')
        assert x('.15776')-x('.10111')==x('.05665')<x('.068')-x('.009')
        assert x('.1559')/2>x('.05665') and x('.1559')/2>8*b
        rem=x('.5')-x('6.5')*G+x('18.5')*b+x('.0016')+13*D
        assert rem<-x('.00009')
        for ga in map(x,('.4','.4015','.4685')):
            for du,dr,dg in product((0,D),repeat=3):
                u=x('.5')-ga-2*D+du;r=s-ga+D+dr;g=G+9*D+dg
                v,q=r-u,s-r;H=2*s-1+ga-q;A=H+2*v;d=q-g
                assert d>x('.29859') and q<=ga-D and q+2*r<x('.66')
                assert 2*v>=H+ga-q+2*D
                assert G+10*D<=ga-d<=G+12*D and G<=A<=G+10*D and A+d-ga<=-D
                if ga>=x('.4015'):
                    assert A+3*(1-ga+A-d)/2-d-ga<=-5*D/2
                if ga<=x('.4015'):
                    assert A-6*D>x('.10111')
                    assert 1-ga+3*A-3*d<=R-4*(ga-x('.4'))
                    assert 2*A-d<-x('.0957')
                    assert 2*d-2*A-D>x('.3943')
                    assert 1-ga+A-d<=x('.2')+2*G+22*D<x('.40281')
                    assert 2*d-2*A+b0-D>x('.40127')
                    assert 2*d-2*A+b0-D-ga>x('.0012')
                n+=1
        print('s, b-R, b0, residual upper',*[float(t) for t in (s,b-R,b0,rem)])
    print('affine corners',n)
def bookkeeping():
    n=0
    for P,M,T,L in product((1559,1578),(442,488,550),(454,511,566),(495,560,567)):
        if not M<=T<=L:continue
        # exact boundary points of the linear pieces in a,c.
        for a in (0,M,2*T,P):
            if a>P:continue
            for c in (0,max(0,M-a),P-a):
                if c+a>P:continue
                if a<=M:assert 3*a+c-4*min(a+c,M)<=P-2*M
                else:assert 3*a+c-2*a-2*M<=P-2*M
                # alpha=beta=0
                val=3*a-4*L-2*min(M,a)-min(a,2*T)
                if a<=2*T:assert val<=0
                else:assert val+2*(2*P-2*(P-L)-(P-M)-(P-T))<=-P
                n+=1
        # vertices d1,d2,d3 of the piecewise-linear gain.
        for a1,a2,a3 in product((0,T,2*T,P),repeat=3):
            assert a1+2*min(a2,T)+2*min(a3,T)>=min(a1+a2+a3,2*T)
    print('loss branches',n)
def collisions():
    n=0
    # The vector isolation test, with and without collapse to a line.
    for p in (3,5):
        Z=list(product(range(p),repeat=2))
        def add(x,y):return tuple((a+b)%p for a,b in zip(x,y))
        def mul(k,x):return tuple((k*a)%p for a in x)
        for a,b,c in product(Z,repeat=3):
            if (0,0) in [a,b]:continue
            if c in [add(mul(i,a),mul(j,b)) for i,j in product((-1,0,1),repeat=2)]:continue
            S=[(0,0),a,b,add(a,b)];S=S+[add(x,c) for x in S]
            assert any(S.count(x)==1 for x in S)
            for t in range(1,p):
                R=[(x-t*y)%p for x,y in S]
                if not any(R.count(x)==1 for x in R):
                    V=[a,b]+[add(c,add(mul(i,a),mul(j,b))) for i,j in product((-1,0,1),repeat=2)]
                    assert any(y and x*pow(y,-1,p)%p==t for x,y in V)
                    n+=1
    # (15): exact zero is ruled out by gcd restriction.
    ct=0
    for u,v in product(range(18,35),repeat=2):
        if gcd(u,v)>2:continue
        for a,beta in product(range(-8,9),repeat=2):
            if a==beta==0:continue
            z=u*a+v*beta
            assert 0<abs(z)<=2*34*8
            ct+=1
    print('failed line projections with forced residue, gcd probes',n,ct)
def fourier(p,shifts):
    # Equality in Z[T]/Phi_p(T), without roundoff. Omit p denominators
    # of every normalized Kl3 on both sides.
    @lru_cache(None)
    def kl(a):
        row=[0]*p
        if a:
            for m,n in product(range(1,p),repeat=2):
                row[(m+n+a*pow(m*n,-1,p))%p]+=1
        return tuple(row)
    def mul(f,g):
        h=[0]*p
        for i,x in enumerate(f):
            for j,y in enumerate(g):h[(i+j)%p]+=x*y
        return h
    def add(f,g,k=0,m=1):
        for i,x in enumerate(g):f[(i+k)%p]+=m*x
    def red(f):return tuple(t-f[-1] for t in f[:-1])
    @lru_cache(None)
    def poly(x,y,h,nu):
        f=[1]+[0]*(p-1)
        for a,b,sign in shifts:
            t=y-x+b-a; r=(nu*(x+a)-h)*(nu*(y+b)-h)
            if not t%p or not r%p:return None
            f=mul(f,kl(sign*2*r*pow(t,-1,p)%p))
        return f
    samples=[(0,0,0,0),(0,0,0,2),(3,-3,0,2),(1,2,0,0),
             (2,-2,1,2),(1,2,3,1),(2,1,1,2),(0,1,1,0)]
    lhs=[[0]*p for _ in samples];rhs=[[0]*p for _ in samples]
    cnt=0
    for x,y,h,nu in product(range(p),repeat=4):
        if not nu:continue
        f=poly(x,y,h,nu)
        if f is None:continue
        cnt+=1
        for i,(A,B,H,V) in enumerate(samples):
            add(lhs[i],f,A*x+B*y+H*h+V*nu)
    for z,w,nu in product(range(p),range(p),range(1,p)):
        f=poly(z,(z+w)%p,0,nu)
        if f is None:continue
        for i,(A,B,H,V) in enumerate(samples):
            if (H*nu+A+B)%p==0:add(rhs[i],f,(A+B)*z+B*w+V*nu,p)
    assert cnt>0 and [red(h) for h in lhs]==[red(h) for h in rhs]
    print('prime, multiplicity, nonvanishing physical cells, dual tests',p,len(shifts),cnt,len(lhs))
if __name__=='__main__':
    scales();bookkeeping();collisions()
    fourier(5,[(0,0,1)])
    fourier(7,[(0,0,1),(1,1,-1)])
    fourier(11,[(i+2*j+3*k,2*i+j+5*k,(-1)**(i+j+k)) for i,j,k in product(range(2),repeat=3)])
