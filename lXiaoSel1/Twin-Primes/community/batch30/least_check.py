"""One finite LD13 payment. Rational enclosures; the recorded sieve cap and LD13 lower bound are inputs."""
from hashlib import sha256
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys
assert __debug__
root=Path(__file__).resolve().parents[2]
for p,head in [('round84/lead/threshold.py','1b01f89ebd'),('round90/long-divisors/slice_check.py','6b978e146f')]:
    assert sha256((root/p).read_bytes()).hexdigest().startswith(head)
sys.path.insert(0,str(root/'round90/long-divisors'))
from slice_check import K as Kh, mass, m3, log, D_near, D_far
def show(label,v):
    print(label,*('%.13f'%x for x in v))
a,b,c,u=F('.182'),F('.206'),F('.265'),F(2,7)
K=F('3.243310')
r=4/K-1
def expbounds(x):
    n=24
    t=sum(x**j/factorial(j) for j in range(n))
    return t,t+x**n/factorial(n)/(1-x/(n+1))
el,eu=expbounds(r)
assert 0<r<1 and eu<1/(1-2*a) and eu<(1-2*b)/b
# tanh(r/2)=(e^r-1)/(e^r+1)
glo,ghi=[r-2*(e-1)/(e+1) for e in (eu,el)]
assert 0<glo<ghi
def intprice(upper):
    h=b-a
    P=log((1-a)/(1-b),not upper)-h
    Q=log(b/a,not upper)-h
    plate=16*h-2*(4-K)*P
    return plate,plate-2*K*(glo if upper else ghi)*Q
plate,J=zip(intprice(False),intprice(True))
show('one-cut',plate)
show('band',J)
assert J[1]<F('.374572497') and plate[0]>F('.375254365')
def zmin(x):return 2-4*(2*x*x+(1-2*x)**2)
assert zmin(c)==F('.5546') and zmin(u)==F(30,49)
extra=(zmin(u)-zmin(c))*(Kh*m3(u)[0]-F(3,20))
assert extra>F('.00006039')
M206=mass(b)
old=Kh*M206[1]-8*b*b*D_near-zmin(c)*D_far
assert old<F('.669811738')
new=old-extra
show('high: old upper, extra lower, new upper',(old,extra,new))
lo=F('3.79095')
for sign,bill in [('plus',old),('minus',new)]:
    show(sign+' gain floor, ledger w/o angle, full ledger',(extra if sign=='minus' else 0,lo-bill-plate[0],lo-bill-J[1]))
assert lo-old-J[1]>F('2.7465657')
assert lo-new-J[1]>F('2.7466261')
def at(y,n):
    x=F(1,y)
    w=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
    v=w+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(w,v),max(w,v)
t,T=at(5,32)
v,V=at(239,12)
pi,P=16*t-4*V,16*T-4*v
A,B=mass(a)
ordinary=(2+4*log(2)-P*P/6-B-4*(b-a),2+4*log(2,True)-pi*pi/6-A-4*(b-a))
show('ordinary',ordinary)
assert F('2.746262019')<ordinary[0]<ordinary[1]<F('2.746262020')
assert lo-new-plate[0]<ordinary[0]
show('separate band upper', (K*(4*(b-a)+A-M206[1]),K*(4*(b-a)+B-M206[0])))
# exact lattice test of pointwise sorting, both signs of the clipped degree-2 terms
def raw(P):
    d=sum(P)
    return sum((-1)**i.bit_count()*max(0,d-2*sum(t for j,t in enumerate(P) if i>>j&1))**2 for i in range(2**len(P)))
tests=0
for d in (50,81,100,240,501,1000):
    for i in range(1,d//3+1):
        if not a*d<i<=b*d:continue
        two=raw([i,d-i])
        assert two==4*i*(d-i)
        last=0
        for j in range(i,(d-i)//2+1):
            k=d-i-j
            three=raw([i,j,k])
            gap=4*i*(k-j) if 2*k>=d else 2*i*i+2*(k-j)**2
            assert two-three==gap and last<=three
            last=three
            tests+=1
print('point checks',tests)
