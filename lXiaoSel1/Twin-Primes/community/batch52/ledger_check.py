#!/usr/bin/env python3
"""Finite algebra for B52, neither an AP estimate nor a prime-density experiment."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod

n, R, S = map(F, ('.02', '.40', '.16'))
C4 = (2*R+S, F(5,2)*n+R+F(5,2)*S, F(5,4)*n+F(3,2)*R+2*S)
assert C4 == tuple(map(F, ('.960', '.850', '.945')))
assert F('.02')+F('.16')+F('.08') < F('.54')/2
theta = sum(map(F, ('.159', '.299', '.170')))
assert theta == F('.628') > F('.6')-F('.015')/2
assert F('.159')+F('.299')+F('.372') == F('.830')
assert sum(map(F, ('.159','.299','.170','.372'))) == 1
assert F('.372') > F('.17') > F('.165')
x = F(1,14)
assert F('.85')/F('.54')*(x-x*x/2+x*x*x/3) < F('.11')

# Pin the exact finite M6 comparison at k=1, and check product rather than
# lcm when a selected label is also in the exclusion subset.
def m6_k1(N, selected, excluded):
    return sum((-1)**len(B) for a in selected for j in range(len(excluded)+1)
               for B in combinations(excluded,j) if N % (a*prod(B)) == 0)

cases = 0
for a, v, e, w in product((13,17),(31,37),(11,19),(41,43)):
    band = (13,17)
    table = (2,3,5,7)+band
    assert m6_k1(a*v, band, table) == m6_k1(a*e*w, band, table) == 1
    assert m6_k1(a*a*v,band,table) == 0
    E = 10
    assert all(min(v,e,w)>E for _ in (0,))
    # Every divisor <= E of v or e*w is 1, independent of the log weight.
    assert all(v%d and (e*w)%d for d in range(2,E+1))
    cases += 1

series = 0
for a,b,c,j in product((F('.15'),F('.16')),(F('.28'),F('.30')),
                       (F(1),F('1.01')), range(12)):
    split = sum(comb(j,i)*a**i*b**(j-i) for i in range(j+1))
    assert split == (a+b)**j
    assert 1/(1-(a+b)/c)-sum(((a+b)/c)**k for k in range(j+1)) == (
        ((a+b)/c)**(j+1)/(1-(a+b)/c))
    series += 1

phi = 0
for u in range(5,200):
    if all(u%d for d in range(2,isqrt(u)+1)):
        assert F(1,u-1)/(1-F(1,u-1)) == F(1,u-2)
        assert F(1,u-2)-F(1,u) == F(2,u*(u-2)) <= F(4,u*u)
        phi += 1

checks = 0
def form(x,y):
    return 2*x[0]*y[0]+3*x[1]*y[1]
for a,b,j,k in product(range(-4,5),repeat=4):
    Bl = (a,b)
    W = (3*b,-2*a)
    J = (j,k)
    Y = (a-W[0],b-W[1])
    assert form(Bl,W)==0
    assert form(Bl,Bl)==form(Y,Y)-form(W,W)
    Z = (Y[0]+j,Y[1]+k)
    assert form(Y,Y)-form(Z,Z)==-2*form(J,Bl)+2*form(J,W)-form(J,J)
    checks += 1

X = 3**25+1
assert X > (2+F(2,X))**25  # once X^.04 exceeds 2+2/X, the s supports don't meet
print("C.4", [float(x) for x in C4], "true-prime BV", .26, .27)
print(f"M6/cofactor {cases}, binomial/series {series}, local density {phi}, signs {checks}")
