"""R96-L1. Signed small-cut prices, directed rational limits. Python 3."""
from fractions import Fraction as F
from math import factorial as fac
assert __debug__
N=10_000
Q=10**30
# lower and upper for rho(i/N), respectively
lo=[Q]*(N+1); hi=[Q]*(N+1)
h0=Q*N; l0=Q*(N-1)
for i in range(N+1,16*N+1):
    a=l0//(i-1)
    b=-(-h0//i)
    assert 0<=a<=b<=hi[-1]
    lo.append(a); hi.append(b)
    h0+=hi[i]-hi[i-N]
    l0+=lo[i]-lo[i-N+1]
def gu(i):
    if 6*i<=5*N: return Q*6//5
    return -(-N*hi[max(0,i-N)]//i)
def gl(i):
    if 6*i<=5*N: return Q*6//5
    return N*lo[max(0,i-N)]//i
def ix(t):
    n=t*N
    assert n.denominator==1
    return int(n)
def loglo(t):
    z=(t-1)/(t+1)
    assert 0<z<1
    return 2*sum(z**(2*j+1)/(2*j+1) for j in range(80))
assert (1-loglo(F(2))-3*loglo(F('1.275'))+F('.55'))/F('3.55')<F('.038')
assert (F('.566')+F('.038'))/2<=F('.302')
# log 2 < .694 (atanh remainder ratio <= 1/9)
assert loglo(F(2))+3*F(1,3)**161 < F('.694')
assert F(1)+F('.694')+F('.57')<=F('.566')*4
assert hi[ix(F('2.55'))]*1000<132*Q
assert F('.562')/(F('.249')-F(1,75))<F('2.4')
assert 16*F('.5333')+91*F('.1314')<F('20.5') and F('.5333')<F(8,15)
assert F('3.55')*F('.1314')<F('.4667')
assert 3*F('.0333')+F('.0314')<F('.1314') and 4*F('.0328')<F('.1314')
assert 2*F('.0333')<F('.1314')
assert F('.09')+F('.0333')<F('.1314')
assert F('.0227')*19+F('.068')<F('.5')
assert F('.0254')*17+F('.0643')<F('.5')
for d,b in [(F('.0227'),F('.068')),(F('.0254'),F('.0643'))]:
    assert 7*d+5*b<F('.5') and 2*d+F(1,75)<b
    assert (F('.5')-d)>6*b
assert N>=5000
# Verify the greedy witness if r<D: select one eligible or accumulate small.
def routing():
    c=0
    for r in range(0,334):
        d=328 if 314<=r<333 else 333
        if r>=d:
            assert r+d<1314
            continue
        # when all selected factors are <2d
        for j in range(d-r,2*d+1):
            assert r+d+j>=2*d and r+d+j<=1314
            c+=1
        assert r+d+2*(d-r)<=1314
        # or one eligible factor >=2d in its own slot
        assert 2*d<=1314
    print('witness endpoints with one selected factor',c)
routing()
variants=[('M','.0227','.068','.286'),('I','.0254','.0643','.286'),('II','.0333','.1314','.302')]
def cost(v,mode,d,b,c1):
    D=ix(F(d)*v); lam=F(b); C=F(c1); B=F('.286')
    assert D>=N
    # J(delta V), ordinary shift price
    general=F(sum(2*(i+1-D)*hi[i] for i in range(D,14*N)),N*N*Q)+F(32,fac(14))
    adjust=far=0
    if mode=='II':
        d1=ix(F('.0328')*v)
        H=ix(F('.0314')*v)
        H2=ix(F('.09')*v)
        adjust=F(sum((i+1)**2*(gu(i+d1)-gl(i+1+D)) for i in range(H,D)),N**3*Q)
        far=F(sum((i+1)**2*gu(i) for i in range(H2,14*N)),N**3*Q)+F(18,fac(13))
    # actual excess over the ordinary allowance at each common ratio
    s1=F(sum((i+1)**2*(gu(2*i)-gl(i+1+D)) for i in range(D)),N**3*Q)
    s2=F(sum((i+1)**2*(N*(hi[N+2*i]-lo[i+1+D])-(D-N-i-1)*gl(i+1+D)) for i in range(D-N)),N**4*Q)
    assert min(s1,s2)>0
    unit=8*B/v
    normal=unit*(general+adjust+far)+F(28,fac(v//2-7))
    narrow=8*C*(s1+s2)/(v*v*lam)
    return normal,narrow
caps={75:F('.076621007'),80:F('.07900480'),100:F('.08730346')}
def up(x):return -(-x*10**12//1)
def dn(x):return x*10**12//1
for variant in variants:
    for v in (75,80,100):
        n,s=cost(v,*variant)
        c=n+s; f=4-F(8,v)-c-caps[v]
        both=f-F('1.303399003')
        minus=both+F('.0007173255')
        print(variant[0],v,*map(up,(n,s,c)),*map(dn,(f,both,minus)))
        if v==75:
            assert minus>F({'M':'2.50345738','I':'2.50588356','II':'2.51075364'}[variant[0]])

