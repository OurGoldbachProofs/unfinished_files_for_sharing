"""Local tests for row-law and DG / LC. No data on asymptotic truth."""
from math import comb,prod,gcd,log,exp
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
assert __debug__
def unit(x,n):return gcd(x,n)==1
def subsets(items):
    return (j for k in range(len(items)+1) for j in combinations(items,k))
def C(t,r):return sum((-1)**i*comb(t,i) for i in range(r+1))
for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
    for h in range(p):
        if not unit(h*(h+2),p):continue
        b=[x for x in range(1,p) if (x*h+2)%p]
        assert len(b)==p-2
        assert sum((x*(h+2)-2)%p==0 for x in b)==int((h+1)%p!=0)
m=5*7*11
count=0
for h in range(m):
    if not unit(h*(h+2),m):continue
    values=[gcd((h+2)*b-2,m) for b in range(m) if unit(b*(h*b+2),m)]
    for J in subsets([5,7,11]):
        d=prod(J)
        assert F(sum(d0%d==0 for d0 in values),len(values))==prod(F(int((h+1)%p!=0),p-2) for p in J)
        assert F(values.count(d),len(values))==prod(F(int((h+1)%p!=0),p-2) if p in J else 1-F(int((h+1)%p!=0),p-2) for p in [5,7,11])
        count+=1
print('CRT conditions',count)
cases=0
for s in (1,2,3):
  for T in product(range(11),repeat=3):
    U=[C(t,2*s+2*j) for j,t in enumerate(T)]
    V=prod(U)-sum(comb(t,2*s+2*j)*prod(U[:j]+U[j+1:]) for j,t in enumerate(T))
    assert V<=int(not any(T))<=prod(U)
    cases+=1
print('sandwich',cases)
# All admissible b at a finite X under the actual law. The literal
# D is then <5. Exercise instead an explicitly artificial prefix of primes
# below 37 for first-miss and divisor recombination; never a limit test.
X=10**6;L=log(X)
assert log(4)<L**.125<log(5)<L**.25<log(7)
bvals=[5**j for j in range(1,20) if j*log(5)<=L**.25*log(L)**2]
assert max(bvals)*5>exp(L**.25*log(L)**2)
assert 37**200<=X**53<41**200
Q=(2,3,5,7,11,13,17,19,23,29,31,37)
def least(n):
    return next((p for p in Q if n%p==0),41)
tot=Counter()
for h in range(X+1,X+20001):
    if least(h*(h+2))<41:continue
    for b in bvals:
        if least(b*h+2)<41:continue
        n=(h+2)*b-2
        assert b%3==1 and least(n)>3
        A=[p for p in Q if n%p==0]
        assert sum((-1)**len(J) for J in subsets(A))==int(least(n)>37)
        assert all((h+1)%p for p in A)
        assert int(least(n)>7)-int(least(n)>37)==sum(int(p>7 and p==min(A)) for p in A)
        tot[least(n)]+=1
print('sample b',bvals,'least p (41 stands for >37)',sorted(tot.items()))
assert len(tot)>2 and tot[41]>0
assert F(1,128)-F(1,500)>F(1,400)>F(1,600)