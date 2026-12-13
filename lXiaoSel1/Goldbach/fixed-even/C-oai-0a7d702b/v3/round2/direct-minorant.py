"""Rational bounds for the three-prime modulus lower sieve."""
from fractions import Fraction as F
from itertools import product
from math import factorial,comb

def exp_lo(x):
    return sum(x**j/factorial(j) for j in range(8))
S,M=F(433,1000),F(95,1000)
assert exp_lo(S)>F(151,98) and exp_lo(M)>F(301,274)
def log_hi(r):
    # atanh series with geometric tail
    t=(r-1)/(r+1)
    assert 0<=t<1
    return 2*(t+t**3/(3*(1-t*t)))
two=sum(log_hi(F(576-h,424))*F(1000,(999-h)*h) for h in range(98,151))
total=F()
for i,j,k in product(range(11),range(4),range(3)):
    if i+j+k<2 or i*98+j*274+k*424>1000 or i*151+j*301+k*1000<1000:
        continue
    # h is the number of G primes below the sqrt(1.5 x) cutoff.
    hmin=max(k-1,0)
    hmax=k-int(i*151+j*301+k*500<1000 and k!=0)
    if k==2 and i+j==0:
        hmax=1  # remove the measure-zero strip only in the main integral
    assert hmin<=hmax
    intercept=1-i-j+comb(i,2)-comb(i,3)+F(i*j,3)
    assert intercept-hmin<=0,(i,j,k,hmin)
    if k==2 and i+j==0:
        assert intercept-2<0
    loss=hmax-intercept
    if not loss:continue
    m=S**i*M**j/(factorial(i)*factorial(j))
    if k==2:
        assert (i,j)==(1,0)
        m=two
    elif k==1:
        m/=max(F(424,1000),1-F(151*i+301*j,1000))
    else:
        m*=i/S+j/M
    total+=loss*m
    print((i,j,k),loss,float(loss*m))
print('total interval, in millionths',total*10**6//1,total*10**6//1+1)
assert total<F(183,1000)
dfi=F(10014,20000)+F(3,8)*F(1002,1000)+F(11,48)*F(5011,10000)
assert dfi<F(992,1000)
