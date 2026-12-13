from decimal import Decimal, getcontext
getcontext().prec=100
q=2
primes={}
S=Decimal(4)
for e in range(1,81):
    primes[e]=(q**e-sum(d*m for d,m in primes.items() if e%d==0))//e
    if e>1:
        a=Decimal(2**e-1)
        S*=(1-1/(a*a))**primes[e]
# 1-product tail <= sum of lost Euler factors <= sum_{e>80}2^(2-e)/e.
tail=Decimal(4)*Decimal(2)**-80/81
lo=S*(1-tail)
assert Decimal('3.3315135397')<lo<S<Decimal('3.3315135398')
print('partial_80',S)
print('tail_abs_upper',S-lo)
print('published_interval_checked')
