"""R93r. Directed rational ledger; project tables read as literal integers only.
Hypotheses in lean-triangle.md. Does not invoke Lean or execute imported sources."""
import ast,re
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
assert __debug__
root=Path(__file__).resolve().parents[2]
def source(rel):
    b=(root/rel).read_bytes()
    print(rel,sha256(b).hexdigest()[:12])
    return b.decode('utf8')
def table(data,key):
    a=ast.literal_eval(re.search('^'+key+r'=(\[.*?\])$',data,re.M)[1])
    assert all(type(x)==int for x in a)
    return a
s74=source('round74/lead/price.py.txt')
R3=table(s74,'rows')
R4=table(s74,'rows4')
R6=table(source('round86/lead/fixed86.py'),'PRICE')
assert (len(R3),len(R4),len(R6))==(30,13,128)
Q=10**15
T=F('.91644309296')
strip=F('.321932377354')
a=F('.279')
b=F(2,7)
def logu(z):
    x=(z-1)/(z+1)
    assert 0<x<F(1,3)
    return 2*sum(x**(2*j+1)/(2*j+1) for j in range(18))+2*x**37/(37*(1-x*x))
def m3(a):
    # -log(1-x)/((1-x)(2-x)); x=(1-3a)/(1-2a).
    x=(1-3*a)/(1-2*a)
    assert 0<x<F(2,5)
    h=c=y=F(0)
    for j in range(1,80):
        h+=F(1,j)
        c=(h+c)/2
        y+=c*x**(j+1)/(j+1)
    # c_j <= H_j <= j
    return y,y+x**81/(1-x)
def K(i,extra):
    return F(10,3)-F(14699938849160+R3[i//2-279]+R4[i//5-111]+extra*R6[i//2-206],Q)
def price(hi,triple,extra):
    c=F(0)
    for i in range(558,618):
        l=F(i,2000)
        if l>=hi:break
        z=min(hi,F(i+1,2000))
        cost=(m3(l)[1]-m3(z)[0] if triple else logu(z*(1-l)/(l*(1-z))))
        assert 3<K(i,extra)<4 and cost>0
        c+=cost*K(i,extra)
    assert hi<=F('.309')
    return c
def show(x):
    s=10**14
    return f'{int(x*s)//s}.{int(x*s)%s:014d}' if x>=0 else '-'+show(-x)
for extra in (0,1):
    print('R86 fixed input used?',bool(extra))
    triple=F(3,20)+price(b,True,extra)
    print('triple debit',show(triple),'reduction from R75 listed',show(F('.197068543947')-triple))
    for q in ['.30438','.30442','.304429','.304430','.30446','.304469','.3044697','.30447']:
        f=price(F(q),False,extra)
        net=T-strip-triple-f
        if (not extra and q=='.304429'):assert net>F('.00000377')
        if (extra and q=='.304469'):assert net>F('.00001073')
        print(q,'F',show(f),'net',show(net))
# Paper refinement only: epsilon0=1e-8 in the grid witness (not the sieve margin).
for fee in (F(84,10**5)+F(1,10**8),F(84,10**5)):
    high=F(3200004,10**6)*F(46611,10**6)+fee/(1-F(1,10**6))
    gain=F(3,20)-high
    print("grid charge, high, gain, net .30447",fee,show(high),show(gain),show(net+gain))
    assert net+gain>F('.000000080')

