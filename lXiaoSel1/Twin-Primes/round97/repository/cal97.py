"""R97r-K · No floating-point comparisons. Reports use outward rounding."""
from fractions import Fraction as Q
one=Q(1)
a=Q(182,1000)
b=Q(206,1000)
t=Q(475,1000)
class B:
    def __init__(self,x,y=None):
        self.x=Q(x)
        self.y=Q(x if y is None else y)
        assert self.x<=self.y
    def __neg__(self): return B(-self.y,-self.x)
    def __add__(self,v):
        h=v if isinstance(v,B) else B(v)
        return B(self.x+h.x,self.y+h.y)
    __radd__=__add__
    def __sub__(self,v): return self+(-v)
    def __rsub__(self,v): return -self+v
    def __mul__(self,v):
        h=v if isinstance(v,B) else B(v)
        d=[z*w for z in (self.x,self.y) for w in (h.x,h.y)]
        return B(min(d),max(d))
    __rmul__=__mul__
    def ratio(self,v):
        assert self.x>0
        return B(v/self.y,v/self.x)
    def print(self,n,k=15):
        def fm(z):
            s=str(abs(z)).zfill(k+1)
            return ('-' if z<0 else '')+s[:-k]+'.'+s[-k:]
        print(n,fm(self.x*10**k//1),fm(-((-self.y)*10**k//1)))
def ln(x):
    x=Q(x)
    if x<1:return -ln(1/x)
    z=(x-1)/(x+1)
    assert 0<=z<=Q(3,5)
    l=sum(2*z**i/i for i in range(1,121,2))
    return B(l,l+2*z**121/(121*(1-z*z)))
def li2(x):
    x=Q(x)
    assert abs(x)<=Q(3,4)
    l=sum(x**i/(i*i) for i in range(1,151))
    r=abs(x)**151/(151*151*(1-abs(x)))
    return B(l-r,l+r)
def A(x):
    z=1-2*x
    return x*(4+8*ln(2))-2*(li2(2*x)+ln(z)*ln(1+z)+li2(-z))
def C(x):
    z=1-2*x
    return 4*ln(x)-12*x+4*z*(1-ln(z))-8*x*(ln(x)-1)+2*(li2(2*x)+ln(z)*ln(1+z)+li2(-z)+li2(1-x))+ln(x)*ln(x)
def exact_grid():
    both=[0,0]
    for i in range(19,34):
        for j in range(i,(100-i)//2+1):
            x,y=Q(i,100),Q(j,100)
            z=1-x-y
            f=1-sum(max(1-2*r,0)**2-max(2*r-1,0)**2 for r in (x,y,z))
            assert f==8*x*y-2*max(1-2*z,0)**2
            if z>=one/2:
                assert f/(x*y*z)==8/z
            else:
                assert f/(x*y*z)==8/x+(8-2/(x*(1-x)))*(1/y+1/z)
            both[z<one/2]+=1
    assert all(both)
    print("rational grid, both branches",both)
def run():
    exact_grid()
    v3a=A(Q(1,4))-A(a)
    v3c=C(Q(1,3))-C(Q(1,4))
    v3a.print("V3 first")
    v3c.print("V3 second")
    v3=v3a+v3c
    v2=4*(b-a)
    ut=4*(one/2-t)
    assert v2==Q('.096') and ut==Q('.100')
    v3.print("V3 std")
    g=Q('3.916959907991')
    error=Q('.01802750774')
    gate=Q('.45156505')
    req=g-error-gate
    V=1+3*(v2+v3)
    for n,w,d in [('three',V,req-Q('.324331')),('four',V+ut,req)]:
        w.print(n+' standard')
        B(d).print(n+' forced')
        (d-w).print(n+' gap')
        rel=w.ratio(d)
        rel.print(n+' ratio')
        lower=d+gate-w
        lower.print(n+' lower for T1 under these benchmarks')
        assert rel.x>Q('1.45651922' if n=='three' else '1.53613817')
        assert (d-w).x>Q('.9788584428' if n=='three' else '1.2031894428')
        assert lower.x>Q('1.43042349' if n=='three' else '1.65475449')
    assert Q('.2853926357')<v3.x<=v3.y<Q('.2853926358')
    d5=Q(2,5)*Q('3.243310')*(1-5*a)**4/(24*120*a**5)
    assert d5<Q('.000148003')
    g1=Q('3.923040092010')
    sw=g1+3*d5-2-V
    sw.print('Sigma_W upper under the three benchmarks')
    assert sw.y<Q('-.22069380')
    t1=sw+2-ut+Q('.01807324550')
    t1.print('T1 upper under the four benchmarks')
    assert t1.y<Q('1.69738')
if __name__=='__main__':run()
