"""R22: mixed upper estimates for the true E,B ordered intersection.
Python 3, no external dependencies. All certificate decisions rational.
"""
from fractions import Fraction as F
assert __debug__
S=10**15
def up(n,d):
    return -(-n//d)
def logup(n,d):
    # 0 <= (n-d)/(n+d) <= 1/2. Positive odd atanh series.
    a=n-d; b=n+d
    assert 0<=2*a<=b
    z=up(S*a,b)
    t=0
    for i in range(1,52,2):
        t+=up(z,i)
        z=up(z*a*a,b*b)
    return 2*(t+up(4*z,3*53))
def lg(v):
    return F(logup(v.numerator,v.denominator),S)
def plus(v):
    # integral log t/(1+t), 1..v. y=1-1/t.
    y=1-1/v
    assert F(0)<=y<=F(1,5)
    H=C=T=F(0)
    for j in range(1,31):
        H+=F(1,j)
        C=(H+C)/2
        T+=C*y**(j+1)/(j+1)
    # C_j <= j
    return T+y**32/(1-y)
def cost(a,b,k,R=238000):
    # k=t/rho. z=1/5 is the level switch, g=83/400 optional BV.
    z=F(1,5);g=F(83,400)
    assert 3*F(1,5)==k*a+a and z<=b and b<=F(26,100)
    assert all((m*R).denominator==1 for m in (a,z,g,F(3,5)))
    N=int(F(3,5)*R)
    total=0; d=k-1
    for i in range(int(a*R),int(z*R)):
        j=i+1
        total+=up(2*R*logup(j*d.numerator,(N-2*j)*d.denominator),i*(N-j))
    first=F(total,S)
    def high(h):
        assert h<=F(1,4)<=b
        J=2*lg((1-h)/(3*h))+lg(3*b/(2-5*b))
        return 2*(1+plus(k-2))*J
    # BV term uses t'=.5-y; s=(1-y)/4; y/s * (t'-s)/(t'-y).
    total=0
    for i in range(int(z*R),int(g*R)):
        j=i+1
        total+=up(4*R*logup(d.numerator,d.denominator),i*(R-j))
        total+=up(4*R*logup(2*j*(R-3*j),(R-j)*(R-4*j)),i*(R-2*j))
    mid=F(total,S)
    simple=first+high(z)
    stronger=first+mid+high(g)
    e=F('.035174825')
    print("a,b,k",a,b,k)
    print("first, middle, high(.2), high(.2075)",*[float(v) for v in (first,mid,high(z),high(g))])
    print("constants, simple and BV",float(simple),float(stronger))
    print("costs, simple and BV",float(e*simple),float(e*stronger))
    return e*simple,e*stronger
if __name__=='__main__':
    s,t=cost(F(12,85),F(26,100),F(13,4))
    assert s<F('.070575') and t<F('.069901')
    s,t=cost(F(1,7),F(1,4),F(16,5))
    assert s<F('.061417') and t<F('.060626')

