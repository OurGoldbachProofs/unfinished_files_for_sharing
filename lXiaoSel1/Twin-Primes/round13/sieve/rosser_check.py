"""R13 directed constant checks. Run py -3 -B rosser_check.py. No input files."""
from fractions import Fraction as F

def log_bounds(x,n=20):
    assert x>=1
    y=(x-1)/(x+1)
    a=sum(2*y**(2*j+1)/(2*j+1) for j in range(n))
    return a,a+2*y**(2*n+1)/(2*n+1)/(1-y*y)

def exp_lower(x,n=14):
    assert x>=0
    a=u=F(1)
    for j in range(1,n+1):
        u*=x/j
        a+=u
    return a

# gamma > H_n - log(n) - 1/n by integral comparison.
n=1024
ln2=log_bounds(F(2))[1]
glo=sum(F(1,k) for k in range(1,n+1))-10*ln2-F(1,n)
em=1/exp_lower(glo)
assert em<F(562,1000) and ln2<F(694,1000)
sigma=F(531,1000)
beta=F(1,4)
s=sigma/beta
lo=2/sigma*log_bounds(s-1)[0]
r2=1-4/s+3/s*log_bounds(3/(s-1))[0]
hi=em/beta*(1-r2)
assert lo>F(440,1000) and hi<F(112,100)
assert min(2*g-g*g for g in (lo,hi))>F(686,1000)+F(1,10**29)
assert F(23,100)/(F(23,100)-F(1,10)-sigma/32)<F(21,10)
assert F(739,100)/4*log_bounds(F(4,3))[1]<log_bounds(F(2))[0]
print('G interval (directed):',float(lo),float(hi))
for j,target in [(15,394),(20,64)]:
    bound=F(42,10)*F(562,1000)*F(694,1000)**j/(F(1,10)*beta)
    assert bound<F(target,1000)
    print('two-direction debit length >',2*j,':',float(bound))
