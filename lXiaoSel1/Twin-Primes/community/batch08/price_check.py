"""Rational incremental costs after censoring a second medium label. No floats in tests."""
from fractions import Fraction as Q
from math import factorial

def logbounds(r):
    t=(r-1)/(r+1)
    assert 0<t<Q(1,3)
    z=sum(2*t**(2*i+1)/(2*i+1) for i in range(14))
    return z,z+2*t**29/(29*(1-t*t))

def calc(a,e,C,N):
    k=Q(17,4)
    s=1-2*a
    lam=23*e/19
    lo,I=logbounds(1/(2*a))
    _,H=logbounds((1-a)/a)
    J1=I*(I-s)
    J2=lo**2-2*s*I+(Q(1,4)-a*a)*lo+s*s/2
    assert J2>0
    # Check ordinary upper integrand for .45 <= eta < .5.
    assert (4-1/Q(".55")**2)/Q(".05")+Q("5.7")>Q("19.5")
    assert Q("20.02")+43*lam+Q("6.01")*lam*s**2/6 < Q("20.04")
    assert 39+Q("29.27")-61*s/3>66
    A=k/2*(Q("20.04")*J1-66*J2)
    z=Q("6.01")/2*I*s**3/6
    A1=k*z*2*(1-a)*(1+H)
    B=Q("10.01")+43*s+61*s**2/2+Q("6.01")*s**3/6
    R=k*(C-1)
    A2=R*B*(I**2/2*Q("3.14")*e+I/(2*a)*44*e**2)
    A3=R*z*(Q("3.14")*(1+H)*e+44*e**2/a)
    tail=R*7*1100*7**36/factorial(36)*(I**2/2*B+z)
    ans=N-A-A1-A2-A3-tail
    zz=Q("3.6099879500324")-ans
    print(f"eta={a} e={e} C={C}", *(f"{float(v):.13f}" for v in (A,A1,A2,A3,tail,ans,zz)))
    return ans

if __name__=="__main__":
    for a,t in zip((Q(".45"),Q(".46")), (Q(".1101"),Q(".1196"))):
        assert calc(a,Q(".0002"),Q("3.269"),Q(".13035"))>t
        calc(a,Q(".0002"),Q("4"),Q(".12357"))
        calc(a,Q(".00005"),Q("3.269"),Q(".15604"))
