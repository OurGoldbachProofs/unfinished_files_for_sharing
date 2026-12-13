"""Directed critical-pair constants, rational powers and geometric tails."""
from fractions import Fraction as F


def log_bounds(x):
    z=(x-1)/(x+1)
    assert 0 <= z < 1
    lo=2*sum(z**(2*j+1)/(2*j+1) for j in range(80))
    return lo,lo+2*z**161/(161*(1-z*z))


D,b,c,delta=map(F,(".4967",".125",".366",".009"))
u=F(".373")
a=F(".127")
assert D+a+F(".375")<1 and 5*(D+a)-3*u<2
jp,JP=log_bounds(a/b)
_,JU=log_bounds(F(".375")/u)
main=2/D*log_bounds(D/b-1)[0]
tag=1/D*log_bounds(c*(D-b)/(b*(D-c)))[1]
assert jp>F(".01587") and JU<F(".00538") and main-tag>F(".120")
corner=F(".002")*delta**2/(b*b*c*c)*JU/F(".124")
assert corner<F(".00000336")
M2=4*F(".002")
M3=27*F(".002")*F(".044")
lo=(M2*jp*(main-tag)-corner,M3*jp*(main-tag)-corner)
assert M2*F(".01587")*F(".120")-F(".00000336")>F(".0000118")
assert M3*F(".01587")*F(".120")-F(".00000336")>F(".00000116")
cap=2*JP/F(".37")*(F(".002")/(u*F(".625"))+
    F(".002")*F(".044")/(u*F(".266")*F(".315")))
assert cap<F(".00099")
assert 1-2*F(".00000116")/F(".00099")<F(".9977")
assert 2*F(".0000118")/F(".00099")-1>F("-.977")
print("score, half corner",float(main-tag),float(corner))
print("T2,T3 floors and combined cap",float(lo[0]),float(lo[1]),float(cap))
