"""Directed finite checks for common-multiplier.md. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product
from math import factorial
assert __debug__

def primes(n):
    flags=bytearray([1])*(n+1)
    for i in range(2,n+1):
        if flags[i]:
            yield i
            flags[i*i:n+1:i]=bytes(max(0,1+(n-i*i)//i))

def local(k,p):
    s=2*k+2
    if p==2: return F(2**(s-1))
    return F((p-2)**k+(p-3)**(k+1),p*(p-1)**k)/F(p-1,p)**s
def check():
    cases=0
    for p in primes(37):
        for k in [1,2]:
            s=2*k+2
            n=0
            for h in range(p):
                for bs in product(range(1,p),repeat=k):
                    n+=int((h*(h+2))%p!=0 and all(((h*b+2)*((h+2)*b-2))%p!=0 for b in bs))
                    cases+=1
            assert F(n,p*(p-1)**k)==local(k,p)*F(p-1,p)**s
        if p>2:
            assert local(0,p)*local(2,p)/local(1,p)**2==1+F(p-3,(p*p-5*p+7)**2)
    print('local cases',cases)

def cost(k,n=10000):
    s=2*k+2
    hi=F(1)
    for p in primes(n): hi*=local(k,p)
    lo=hi*(1-F(s,n))
    u=F(47,100)
    loss=s*(sum(u**j/j for j in range(s+1,101))+u**101/(101*(1-u)))
    c=F(factorial(s)*2**s)/(1-loss)
    print(s,'sigma bounds',float(lo),float(hi),'price upper',float(c),'combined',float(c*hi))
    if s==4:
        assert c<F('396.075') and hi*c<1912
    else:
        assert c<46425 and hi<F('18.6')

check()
for k in [1,2]:cost(k)
d=F('1.9')-F(115,64)
assert (64*d/3)**2/(46425*F('18.6'))>F('0.0000056')
print('conditional gap, PP coefficient',d,float((64*d/3)**2/(46425*F('18.6'))))