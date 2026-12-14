"""R90 LD13: weighted Parseval enclosures for k=7,9,...,21; retain LD12's geometric tail from 23."""
from fractions import Fraction as F
from math import factorial as fac,isqrt,comb,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round89/long-divisors'))
from riesz_check import exp_upper,atan
A,B=atan(F(1,5))
a,b=atan(F(1,239))
P0,P1=16*A-4*b,16*B-4*a
E=10**21
P=F(int(P0*E),E)
Q=F(int(P1*E)+1,E)
assert 3<P<P0<P1<Q<F(22,7)

def sin_lower(b):
    x=P*b
    y=Q*b
    assert 0<x<y<=2
    return sum((x**(2*i+1) if not i%2 else -y**(2*i+1))/fac(2*i+1) for i in range(12))

def power2_lower(k):
    # lower rational for 2^(4/k) via direct comparisons only
    m,n=E,2*E
    Y=16*E**k
    while n>m+1:
        l=(m+n)//2
        if l**k<=Y:m=l
        else:n=l
    assert m**k<=Y<n**k
    return F(m,E)

def sqrt_up(x):
    m=isqrt(x.numerator*E*E//x.denominator)+1
    assert F(m,E)**2>x
    return F(m,E)

def bound(k,J=40,R=24):
    a=F(4,k)
    # exact squared norm prefactor
    c=Q/(4*a*sin_lower(a/2))
    B=(1-a)*(2-a)*(3-a)*Q/(6*sin_lower(a))
    T=sum(prod(1-a/i for i in range(1,j+1))*power2_lower(k)/
          (2**(4+j)*(4+j-a)) for j in range(R))
    beta_rem=1-k*T/B
    assert 0<beta_rem<1
    terms=sum(comb(j+2,2)*fac(k)*a**k/prod(2*j+1+i*a for i in range(k+1)) for j in range(J+1))
    # binomial <= 3j^2 for j>=1
    extra=3*fac(k)*a**k/(2**(k+1)*(k-2)*J**(k-2))
    V=64*(terms+extra)
    return beta_rem,sqrt_up(F(2**(2*k+2),6*fac(k)**2)/P**2*c**k*V*beta_rem)

def run():
    s=F(0)
    K=23
    for k in range(7,K,2):
        r,x=bound(k)
        print(k,"allowed fraction <=",float(r),"absolute <=",float(x))
        s+=x
    t=exp_upper(4*Q/5)/P*(2/P)**K/(1-(2/P)**2)
    t+=2**(K+1)/(P*fac(K)*(K-2))/(1-F(4,(K+1)*(K+2)))
    print("k>=23 <= ",float(t),"; k>=7 absolute <=",float(s+t))
    assert s+t<F('.113751162')
    # LD12: true test cap and ordinary signed sum
    R=F(324331,100000)*(s+t+F('.01516'))/2
    print("true k>=7 positive <=",float(R),"; gate >=",float(4-R),"; residual >=",float(4-R-F('.669811738')))
    assert R<F('.20905') and 4-R>F('3.79095') and F(324331,200000)*F('.128911162')<F('.20905')
if __name__=='__main__':run()
