"""Independent exact-integer checks for central-triplet.md.
Use Python 3 without -O. Finite tests are not a proof for unbounded factors.
"""
from itertools import product
from fractions import Fraction as F
from collections import Counter
assert __debug__
M=10**6
a=400000; d0=580; ep=22; io=1
B=(4400000-200000-11*d0-14*ep)//8
G=4*B-2*M+4*d0+5*ep
C=2*a-600000-(4*B-2*M)-6*d0-7*ep
assert (B,G,C)==(524164,99086,99710)
assert C>=G+d0+2*ep and C<=a-249100
assert a-ep-G-d0-io==300311>287000
assert 2*B-a+5000+ep<660000
rho=100500
for s in (499990,B):    # affine checks
    lo=4*s-2*M+2*rho+300
    hi=2*M-3*s-rho-300
    assert hi>=326708>287010 and hi-lo>=28752>13000
    assert s-499000-(lo-(s-249990))>=1382
    assert 2*M-2*rho-3*s>=2*113254
    assert 2*M-rho-3*s-hi>=300
    assert 2*M-2*rho-4*s+lo>=300
assert 198000-100400>4000 and 401000<492000
h=F(287000,32768)
assert 275000>499995-249990 and 244000>499995-287000
assert 519000+h*72<B-1
print('B G C',B,G,C,'typeIII width, private slack',hi-lo,s-499000-(lo-(s-249990)))

# Ordered slots, explicitly labelled distinct primes despite equal exponents.
# Exponents in units 1/N. An interior test has V=1 and chi=1 or 0 exactly
# for N below 100. Use all integer partitions of 45 outside the excluded band.
def parts(n,l=1):
    if n==0:
        yield ();return
    for x in range(l,n+1):
        for rest in parts(n-x,x):yield (x,)+rest
def hit(xs,n):
    z=1
    for v in xs:z|=z<<v
    return any((z>>k)&1 for k in range(n*2//5,n*3//5+1))
def signsum(xs,n):
    # dynamic states = two slot masses + joint Mobius exponent
    z=Counter({(0,0,0):1})
    s=0
    for v in xs:
        s+=v
        w=Counter()
        for (x,y,d),c in z.items():
            if not c:continue
            for i,j in ((x+v,y),(x,y+v),(x,y)):
                if max(i,j,s-i-j)*5>=2*n:continue
                w[i,j,d]+=c
                if 10*(d+v)<=n:w[i,j,d+v]-=c
        z=w
    return sum(z.values())
for n in (30,45,60):
    checks=Counter()
    for xs in parts(n):
        if hit(xs,n):continue
        target=6*int(len(xs)==3 and 10000*max(xs)<4685*n)
        assert signsum(xs,n)==target,(n,xs)
        checks[len(xs)]+=1
    print('mesh',n,'unbalanced checked',sum(checks.values()),'triples',checks[3],'max slots',max(checks))
# Example past the .400 threshold with four nontrivial prime slots.
# y=(.401,.401,.198); the split .2005+.2005 occurs without a divisor on
# [.402,.598]. With V=1 on [.190,.402] and unchanged chi this would survive.
xs=(4010,1980,2005,2005)
assert not any(4020<=sum(t*x for t,x in zip(T,xs))<=5980 for T in product((0,1),repeat=4))
