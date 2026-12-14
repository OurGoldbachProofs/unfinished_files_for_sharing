"""R97r-D. Rational enclosures and a finite true-output disjointness check.
X and bands in sample() are explicitly a toy; no cutoff estimate is fitted.
"""
from fractions import Fraction as F
from math import factorial as fac,isqrt,prod,gcd
assert __debug__
def enclosure():
    from four97 import ln
    h,k=ln(F(2));M=4096
    H=sum(F(1,j) for j in range(1,M+1))
    ga=H-12*k-F(1,2*M);gb=H-12*h-F(1,2*(M+1))
    assert F('.5772')<ga<gb<F('.5773')
    def ex(g,m):return sum((-g)**j/fac(j) for j in range(m+1))
    e0,e1=ex(gb,13),ex(ga,14)
    delta=F(2,fac(23));c=F('.01')
    lower=4*(1-k)*(h-c)*(e0-delta)
    upper=4*(1-h)*(k-c)*(e1+delta)
    assert F('.4707851')<lower<upper<F('.4707853')
    print('1e-12 unsigned magnitude of C_b contribution:',lower*10**12//1,-((-upper*10**12)//1))
    semi=8*((F('.02')-F('.01'))-(F('.02')**2-F('.01')**2)/2)/F('.48')
    assert semi==F(197,1200)
    assert lower-semi>F('.3066184')
    print('semi upper, complementary lower * 1e12:',semi,(lower-semi)*10**12//1)
    a,b=ln(F(99,98))
    bot=F('.16')-F('70.08')*(b-c)
    top=F('.16')+F('6.08')*(b-c)
    assert F('.14932180')<bot<top<F('.16092642')
    assert F('.04581981')<(1-k)*bot<(1-h)*top<F('.04938073')
    print('1e-12 unsigned magnitude when F inserted:',(1-k)*bot*10**12//1,-(-(1-h)*top*10**12//1))
    assert 8*(F('.29')*F('4.1')+F(90,fac(18)))+F(4*120,fac(24))<F('9.52')
    B=F('.03')
    assert 12*B+7*(1-B)/2<4 and 20*B+19*(1-B)/2<10
    assert B+23*F('.02')<F('.5')
    assert (1-B)/(2*F('.02'))>24
def sample():
    X=1<<24
    Y=4
    P=bytearray(b'\1')*(2*X+4)
    P[0]=P[1]=0
    for j in range(2,isqrt(len(P)-1)+1):
        if P[j]:P[j*j::j]=bytes((len(P)-1-j*j)//j+1)
    rs=[r for r in range(Y+1,Y*Y+1) if P[r]]
    ps=[p for p in range(17,33) if P[p]]
    A=sum(F(1,r-1) for r in rs)
    assert A==F(3,5)
    for h in [-2,2]:
        seen=set()
        layers=[0]*4
        for p in ps:
            wheel=prod(j for j in range(2,p+1) if P[j])
            for r in rs:
                J=p*r
                for m in range(X//J+1,2*X//J+1):
                    k=J*m+h
                    if not P[k] or gcd(m,wheel)>1:continue
                    n=k-h
                    assert k not in seen
                    seen.add(k)
                    assert p*p<=n and n%r==0 and n//r%p==0
                    assert sum((n//p)%t==0 for t in rs)==1
                    for t in range(2,33):
                        if P[t] and t<r:assert n%t
                        if P[t] and t<p:assert n//r%t
                    layers[0]+=1
                    if P[m]:layers[1]+=1
                    elif any(m%z==0 and P[z] and P[m//z] for z in range(p+2,isqrt(m)+1,2)):layers[2]+=1
                    else:layers[3]+=1
        assert len(seen)==sum(layers[1:])==layers[0]
        print('h,total, m prime/semiprime/other, U on event',h,*layers,1-1/A)
if __name__=='__main__':enclosure();sample()
