"""Directed rational bounds for E-correction.md. No external packages."""
from fractions import Fraction as Q
import json

assert __debug__
def logpair(y):
    assert y >= 1
    z=(y-1)/(y+1)
    assert z<=Q(1,2)
    n=27
    lo=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return lo,lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def loglo(y):
    return logpair(y)[0]
def loghi(y):
    return logpair(y)[1]
def value(x,upper=False):
    a=10**12
    q=-((-x*a)//1) if upper else (x*a)//1
    return f"{q//a}.{q%a:012d}"

a,b=Q('.154'),Q('.26')
m,d=Q(1,4),Q('.55')
s=d/a
assert 2<s<=4 and (1-m)/2 == 1-Q(5,2)*m
assert 2*a<1-Q(5,2)*b < (1-a)/2 < 3*a
L=2/d*loglo(s-1)
U=2*loghi(m*(1-a)/(a*(1-m)))+loghi(b*(1-Q(5,2)*m)/(m*(1-Q(5,2)*b)))
P=2*(L-U)
assert P>Q('4.23256')
g,e,k=Q('3.09276'),Q('.035174825'),Q('4.23256')
B=g*(g-2)+(2*g-k)*e
A=2*g*Q('1.7228')-Q('3.44834')-7
assert 2*g>k and B<Q('3.44834') and A>Q('.20807')
res={"half":{"T_lower":value(L),"mark_cost_upper":value(U,True),"net_lower":value(P),
              "budget_upper":value(B,True),"conditional_margin_lower":value(A)}}

a,b=Q('.132'),Q('.245')
m,d=1-6*a,4*a
assert a < m < b < Q('.25') and (1-m)/2 == 3*a
assert 2*a < (1-b)/2 and d<Q(7,13) and 2*a>Q(3,13)
L=2/d*loglo(d/a-1)
U=2/(3*a)*loghi(m/a)+4*loghi(b*(1-m)/(m*(1-b)))
P=2*(L-U)
assert P>Q('2.03701')
g,e,k=Q('1.962873'),Q('.668975'),Q('2.03701')
B=g*(g-2)+(2*g-k)*e
assert 2*g>k and B<Q('1.190642')
res["unit"]={"T_lower":value(L),"mark_cost_upper":value(U,True),"net_lower":value(P),
             "budget_upper":value(B,True)}
if __name__=="__main__":
    print(json.dumps(res,indent=2))