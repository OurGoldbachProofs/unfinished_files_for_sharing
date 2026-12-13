"""SV finite diagnostics, not simulations of a prime limit or of the random construction."""
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt
def prime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def primes(a,b):
    return [n for n in range(a,b+1) if prime(n)]
# W=6, sieve through 7. All inputs are true primes outside the cutoff.
small=[[13,19,31,37],[43,61,67,73]]
assert all(prime(t) and t%6==1 for t in sum(small,[]))
def sign(t):
    assert t%6 in (1,5)
    return 1 if t%6==1 else -1
Nval={};ones=0;off=0
for i,j in product(range(4),repeat=2):
    e=small[0][i]*small[1][j]
    shifts=set()
    for p,q in product(primes(79,149),primes(151,279)):
        h=-2*sign(p)*sign(q);N=e*p*q+h
        assert N%6==(h//2)%6 and N not in Nval
        chosen=h==2*(-1)**(i+j)
        keep=chosen and N%5!=0 and N%7!=0
        Nval[N]=keep
        if keep:
            assert all(N%t for t in (2,3,5,7))
            shifts.add(h);ones+=1;off+=not prime(N)
    assert shifts=={2*(-1)**(i+j)}
assert 0<off<ones
# Check the CRT principal and every contrast on the complete unit groups.
# Replace q by 2rs/(e q) so each forbidden class is equality.
def contrasts(p):
    return [[1]*(p-1)]+[[int(i<k)-k*int(i==k) for i in range(p-1)]
                            for k in range(1,p-1)]
def dot(u,v):return sum(a*b for a,b in zip(u,v))
for pair in [(5,7),(5,11),(7,13)]:
    a,b=pair
    cells=list(product(range(a-1),range(b-1)))
    c=prod(1-F(1,(p-1)**2) for p in pair)
    v=prod(1-F(1,p) for p in pair)
    n=len(cells);axes=[]
    for i,j in cells:
        f=[contrasts(a)[i][x]*contrasts(b)[j][y] for x,y in cells]
        assert dot(f,f)>0 and all(dot(f,g)==0 for g in axes)
        axes.append(f)
        eig=c*(F(-1,a-2) if i else 1)*(F(-1,b-2) if j else 1)
        for ind,(x,y) in enumerate(cells):
            lhs=sum(h for (r,s),h in zip(cells,f) if x!=r and y!=s)/(n*v)
            assert lhs==eig*f[ind]
        if i or j:assert abs(eig)<=c/(a-2)
    print("CRT",pair,"basis",len(axes),"principal",c,"largest contrast",c/(a-2))
print("distinct outputs",len(Nval),"retained",ones,"of which composite",off)
