"""Numerical enclosure for high-marker.md using standard Decimal ln with guard digits."""
from decimal import Decimal as R, getcontext
getcontext().prec = 55
b = R('.47')
v = R('.375')
a = R('.125')
pad = R('1e-32')  # all loops below < 10^6 terms with inputs and summands O(10)
def U(t): return 4*(b*(1-2*t)/(t*(1-2*b))).ln()
def C(t): return (b*(1-t)/(t*(1-b))).ln()
def P(t): return 5*t.ln()-2*(1-t).ln()-3*(2+3*t).ln()
def Rhs(t): return 2*(t/(1-t)).ln()+2/(1-t)
def Z(t): return (P(v)-P(t) if t<v else 0)+Rhs(b)-Rhs(max(t,v))
def g(u):
    s=min(R(5),(1-u)/a)
    N=2048
    dx=(s-3)/N
    j=sum(dx*(1+dx*i).ln()/(2+dx*i) for i in range(1,N+1))
    return 16*(1+j)/s
cuts=[R(j)/200 for j in range(73,95)]
gm=[g(y) for y in cuts]
def outer(t):
    mass=sum(m*(r/max(l,t)).ln() for l,r,m in zip(cuts,cuts[1:],gm[1:]) if r>t)
    return U(t)-Z(t)-R(10)/3*(mass-C(t))
k=R(1)/3
print('whole high U, C2, Z, M, N lower:', U(k),C(k),Z(k),U(k)-C(k),U(k)-Z(k))
for t in cuts[:5]:
    print('outer',t,outer(t))
assert U(k)-C(k)-pad>R('7.66054') and U(k)-C(k)+pad<R('7.66056')
assert U(k)-Z(k)-pad>R('6.28307')
assert outer(R('.365'))-pad>R('3.1745')
print('checks passed')

