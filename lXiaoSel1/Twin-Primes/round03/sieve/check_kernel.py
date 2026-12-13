"""R3 checks: exact local factor identities, finite labels and coefficients.
This is not a test of the missing estimate K. Run: py -3 -B check_kernel.py
"""
from fractions import Fraction as F
from math import factorial
from itertools import combinations
from functools import reduce
from operator import mul

def check_factors(p):
    c=1-F(1,(p-1)**2)
    b=F(1,p-2)
    de=(1+b)**2-1
    assert c*c*(1+de/p)==c*(1+b/(p-1))==1+F(1,(p-1)**3)
for p in [3,5,7,11,13,17,19,23,101,1009]:
    check_factors(p)

def check_weights():
    for k in [2,3]:
        for divs in combinations([3,5,7,11,13,17,19],k):
            for cutoff in [2,3,7,11,13,19]:
                small=sum(p<=cutoff for p in divs)
                v=sum(F(1,1+sum(r<=cutoff for r in divs if r!=p))
                      for p in divs if p<=cutoff)
                assert v==int(small>0)
check_weights()

def selberg_test():
    # Invert the transform in section 6 directly for a small prime product.
    for k in [2,3]:
        primes=[5,7,11,13]
        for cutoff in [5,35,71,200,1001]:
            prod=lambda l:reduce(mul,l,1)
            fs=[z for i in range(5) for z in combinations(primes,i) if prod(z)<=cutoff]
            gr={prod(z):F(k**len(z),prod(z)) for z in fs}
            jr={prod(z):prod([F(k,p-k) for p in z]) for z in fs}
            G=sum(jr.values())
            mu={prod(z):(-1)**len(z) for z in fs}
            lam={d:sum(mu[r//d]*mu[r]*jr[r] for r in gr if r%d==0)/G/gr[d] for d in gr}
            assert lam[1]==1
            from math import gcd
            assert sum(lam[d]*lam[e]*gr[d]*gr[e]/gr[gcd(d,e)]
                       for d in gr for e in gr)==1/G
selberg_test()

assert F(4*4*400*3200,16*factorial(15)) < F('0.000001')
assert F('.0001')< (F('.44')-F('.161'))**2/160
# log(51/49)=2 sum_j (1/50)^(2j+1)/(2j+1).
assert 8*F(1,50)/(1-F(1,50)**2)<F('.161')
print("PASS local Euler factors, label partition, Selberg identity, all rational slacks")
