"""Exact replay of the four polynomial pieces in kernel.md (6).
Requires Python with sympy. There is no floating point test.
"""
from sympy import Rational as R, symbols, Integer, binomial, integrate, Poly, expand

u, v, x = symbols("u v x")
pieces = [R(4,25), R(403,2000), R(31,100), R(1,2), R(13,20)]
bounds = [9,75,177,51]
poly = 2-v+(1-v)**2/2
endpoints = [u,20*u/13,2*u,Integer(1)]
kernels = [R(9,4)*(v-u)**2,u*(37*v/20-11*u/5),u*(v-u/2)]

for lo,hi,bound in zip(pieces,pieces[1:],bounds):
    ev = lambda t: t.subs(u,(lo+hi)/2)
    f = -u*(1-u)*(R(391,500)-u)
    for a,b,k in zip(endpoints,endpoints[1:],kernels):
        a=max(a,R(31,100),key=ev)
        b=min(b,Integer(1),key=ev)
        if ev(b-a)>0:
            f+=integrate(poly*k,(v,a,b))
    p=Poly(expand(f.subs(u,lo+(hi-lo)*x)),x)
    assert p.degree()<=5
    coefs=[sum(p.nth(j)*binomial(i,j)/binomial(5,j)
               for j in range(i+1)) for i in range(6)]
    assert min(coefs)>R(bound,10000)
    print(lo,hi,min(coefs),">",R(bound,10000))

