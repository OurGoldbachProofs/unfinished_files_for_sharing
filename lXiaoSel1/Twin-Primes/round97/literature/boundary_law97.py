"""R97-L15. Fixed denominator outward interval check on the two pieces of Y."""
from fractions import Fraction as F
from math import factorial
D=10**48
def ceil(n,d):return -((-n)//d)
def box(z):return z if isinstance(z,I) else I(z)

class I:
    def __init__(self,a,b=None):
        if b is None:
            v=F(a)*D;self.lo=v.numerator//v.denominator
            self.hi=ceil(v.numerator,v.denominator)
        else:self.lo=a;self.hi=b
        assert self.lo<=self.hi
    def __neg__(self):return I(-self.hi,-self.lo)
    def __add__(self,other):
        o=box(other);return I(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __sub__(self,other):return self+-box(other)
    def __rsub__(self,other):return -self+other
    def __mul__(self,other):
        o=box(other);z=[a*b for a in (self.lo,self.hi) for b in (o.lo,o.hi)]
        return I(min(z)//D,ceil(max(z),D))
    __rmul__=__mul__
    def __truediv__(self,int_or_frac):return self*(F(1)/int_or_frac)
    def wid(self,n=2):return I(self.lo-n,self.hi+n)
    def claim(self,a,b):
        assert F(a)*D<self.lo<=self.hi<F(b)*D,(a,b,self.lo,self.hi)
    def show(self):
        d=10**20
        return '%s <= value*10^28 <= %s'%(self.lo//d,ceil(self.hi,d))

# log(4/3)=2atanh(1/7); one absolute unit covers the omitted series.
tail=2*F(1,7)**61/(61*(1-F(1,49)));assert tail<1/F(D)
B=I(2*sum(F(1,(2*j+1)*7**(2*j+1)) for j in range(30))).wid(1)
B.claim('.28768','.28769')
L=F(63,4)
def calc(t):
    assert 0<=t.lo<=t.hi<=3*D//5
    # Under 0<=t<=.6 both S and C have alternating decreasing tails;
    # the leading omitted terms are <1/D using lambda^2 t^2<6.
    assert F(6**36,factorial(72))<1/F(D)
    assert F(1,factorial(50))<1/F(D)
    z=-L*t*t
    C=I(0);S=I(0);E=I(0)
    for i in reversed(range(36)):
        C=C*z+F(1,factorial(2*i))
        S=S*z+F(1,factorial(2*i+1))
    for i in reversed(range(50)):E=E*(-t/2)+F(1,factorial(i))
    C=C.wid();S=(S*t).wid();E=E.wid()
    T=t*S+(S-t*C)/(2*L)
    return E*(C+S/2),-16*E*S,6*E*T,6*E*(S+t*C+t*S/2-T/2)
def price(v):
    t=I(v)
    assert t.lo>=B.hi and t.hi<=2*B.lo
    y,dy=calc(t)[:2]
    y0,dy0,a,da=calc(t-B)
    return y+a,(1-y-a-dy-da+F(3,4)*(1-y0-dy0))/2
for v in ('.5','.52','.57'):
    y,S=price(v)
    print(v,'Y:',y.show(),'8 int:',S.show())
    if v=='.5':
        y.claim('.00036','.00037')
        S.claim('2.1844441066','2.1844441068')
        (2-S).claim('-.1844441068','-.1844441066')
    else:y.claim('-.06','-.019')
# Every slack in the first table is strictly larger than the desired rate.
# Verify .74*3.15 - log 10 > .0125 without floating-point logs.
x=F(74,100)*F(63,20)-F(1,80)
assert sum(x**i/factorial(i) for i in range(13))>10
assert F(1,40)>F(1,80)
print('PASS; no assertion of a twin lower bound or finite-X approximation.')

