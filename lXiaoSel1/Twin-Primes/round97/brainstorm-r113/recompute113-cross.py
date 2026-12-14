"""Independent R113 1+7 cross-check. Does not read attack113.py."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb,factorial
from pathlib import Path
import runpy
HERE=Path(__file__).resolve().parent
PIN=lambda p,h: p if sha256(p.read_bytes()).hexdigest()==h else None
FA=F('.026'); FB=F('.100'); B=F('.1251'); W=1-7*B
Q0,Q1=F('7.8575'),F('10.46')
K=F(324331,100000)
def poly(*factors):
    a=[F(1)]
    for b in factors:
        z=[F(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):z[i+j]+=x*y
        a=z
    return a
def lo(x,digs=24):
    return x*10**digs//1
def hi(x,digs=24):
    return -((-x)*10**digs//1)
def show(n,digs=24):
    return ('-' if n<0 else '')+str(abs(n)//10**digs)+'.'+str(abs(n)%10**digs).zfill(digs)

def independent_slope_and_log():
    project=HERE.parent/'brainstorm-r111'/'recompute111.py'
    assert PIN(project,'9d92c619020cf7fc31cbd2313559a6c06b16c15a771937f41da964a3885ef072')
    lib=runpy.run_path(str(project))
    g=lib['Profile'](lib['masses']())
    yprec=lib['Y']
    s=F(1,2*10**12)
    c0up=F(yprec,g.lo[-1])
    c0up/=1-c0up*s
    def chord_l(i):
        return F((g.lo[i+1]-g.hi[i])*10000,g.hi[-1])
    g25=chord_l(2500)
    g48=chord_l(4799)
    print('directed upper/lower/lower slope x1e-16',hi(c0up,16),lo(g25,16),lo(g48,16))
    assert c0up<F('2.246') and g25>F('2.170') and g48>F('1.873')
    ll=lib['lnlow'](487,450); D=lib['PREC']
    return F(ll-1,D),F(ll+101,D)

def geometry():
    assert W==F('.1243') and 1-6*B==F('.2494')
    assert 4*B>F('.48') and 3*B+W-FA<F('.4799')
    assert 3*B+FB<F('.4799')
    for i,z in enumerate(map(F,('.098','.289','.621','.395','.893'))):
        x=F('.125')+F(i,40)
        assert z<=F('.098')+F('10.46')*(x-F('.125'))
    ref=15*(3*B+W-F('.4799'))
    uppergrad=22*F('2.246')-7*F('2.170')-35*F('1.873')
    assert uppergrad==F('-31.333')
    assert ref==F('.2955')
    r_margin=-(uppergrad+F('9.851'))*FA-F('1.873')*ref
    assert r_margin==F('.0050605')
    print('R margin at a=.026 over 9.851a',r_margin)

def integral(logband):
    Z=F(7**7,factorial(6)*factorial(7))
    # Closed form integral after z=1-a:
    # (1-z)(Q0+Q1-Q1 z)^2(z-7B)^6/z^7 .
    pol=poly([1,-1],[Q0+Q1,-Q1],[Q0+Q1,-Q1],*([(-7*B,1)]*6))
    left,right=1-FB,1-FA
    assert right/left==F(487,450)
    rat=sum(c*(right**(k-6)-left**(k-6))/(k-6) for k,c in enumerate(pol) if k!=6)
    log=pol[6]
    ll,lh=logband
    bas,top=[Z*(rat+log*p) for p in ((ll,lh) if log>=0 else (lh,ll))]
    # Independent original polynomial integration with t=w-a:
    # (w-t)(Q0+Q1 w-Q1 t)^2 t^6 (w-t)^j
    A,L=W-FB,W-FA
    p0=poly([W,-1],[Q0+Q1*W,-Q1],[Q0+Q1*W,-Q1])
    pts=F(0)
    for j in range(7):
        p=poly(p0,*([(W,-1)]*j))
        pts+=Z*comb(6+j,6)*sum(c*(L**(k+7)-A**(k+7))/(k+7) for k,c in enumerate(p))
    print('lead paper positive truncated polynomial (independent)',show(lo(pts)),show(hi(pts)))
    print('closed form directed lower-integrand J',show(lo(bas)),show(hi(top)))
    assert F(1024899,10**14)<=pts<=bas<=top
    assert F(3324067,10**14)<=K*pts
    print('old rounded checks units 1e-14',lo(pts,14),lo(K*pts,14))
    assert (lo(pts,14),lo(K*pts,14))==(1024899,3324067)
    print('closed form K credit bracket',show(lo(K*bas)),show(hi(K*top)))

def parent_units():
    same=F(11690148676890850314411763,274658203125000000000000000000000)
    other=F(3324067,10**14)
    print('conservative disjoint sum lower',show(lo(same+other)))
    assert F('.100')<F('.102')
    ld71=F(5054274412205,10**15)*K
    for x in [F('4.753045909558'),F('4.748594742231')]:
        old=x-F(108083345946,10**14)-ld71
        a=old-same-other
        print('old exact',show(hi(old)),'combined exact value up',show(hi(a)),
              'at 1e-14 from exact old',show(hi(a,14),14),
              'from displayed old up',show(hi(F(hi(old,14),10**14)-same-other,14),14))
if __name__=='__main__':
    assert PIN(HERE/'attack.md','3111674af511f8d012d47a57e6db0e3549deccd4a900b0031f0a143d617f5144')
    geometry()
    integral(independent_slope_and_log())
    parent_units()
