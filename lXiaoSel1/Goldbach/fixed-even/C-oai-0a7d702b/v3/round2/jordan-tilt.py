"""Exact rational upper errors for jordan-tilt.md. No prime measurements."""
from fractions import Fraction as Q
from math import factorial

def exp_lo(y,n=100):
    # Horner evaluation of sum through n at nonnegative y.
    t=Q(1)
    for j in range(n,0,-1):
        t=1+t*y/j
    return t

def log_bounds(z):
    z=Q(z)
    assert 1<=z<=2
    v=(z-1)/(z+1)
    lo=2*sum(v**(2*j+1)/(2*j+1) for j in range(20))
    return lo,lo+2*v**41/(41*(1-v*v))

LOG2=log_bounds(2)
def log_upper(m):
    j=m.bit_length()-1
    return j*LOG2[1]+log_bounds(Q(m,2**j))[1]

def constants():
    # Machin formula, alternating series through the sixth and seventh terms.
    def at(n,k):
        return sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(k))
    pi_lo=16*at(5,6)-4*at(239,7)
    pi_hi=16*at(5,7)-4*at(239,6)
    low,high=Q('1.273'),Q('1.274')
    assert low<4/pi_hi<4/pi_lo<high
    # C from the angular Laplace transform.
    M=128
    h=sum(log_upper(j)/(4*j*j-1) for j in range(1,M+1))
    h+=(1+Q(1,M*M))*(1+log_upper(M))/(4*M)
    assert 2*high*h < log_bounds(Q('1.85'))[0]
    # Half-Cauchy logarithmic mean and gamma lower bound.
    catalan_hi=sum(Q((-1)**j,(2*j+1)**2) for j in range(11))
    mean_hi=LOG2[1]/2+2*catalan_hi/pi_lo
    assert (1+high)*mean_hi < 3*LOG2[0]+log_bounds(2*pi_lo*Q('1.35')/8)[0]
    gamma_hi=sum(Q(1,j) for j in range(1,257))-8*LOG2[0]
    assert 1+(low-1)*(1-gamma_hi)>Q('1.11')
    assert Q('1.35')*2*Q('1.85')/Q('1.11')<=Q('4.5')
    assert Q('1.35')/low<Q('1.07')
    assert Q('1.35')*2*Q('.85')<Q('2.3')

def pow_upper(s):
    # s^(637/500), rounded up on a 1/1000 grid by integer comparison.
    x=s**637 * 1000**500
    lo,hi=0,1000*s*s
    while lo+1<hi:
        m=(lo+hi)//2
        if m**500>=x:
            hi=m
        else:
            lo=m
    assert hi**500>=x
    return Q(hi,1000)

def analytic_error(s,b):
    y=s*b
    m=3*s
    assert y<m
    # Upper series for J(y) and lower series for (exp(y)-1-y)/s.
    t=Q(1)
    J=Q(0)
    for j in range(1,m+1):
        t*=y/j
        J+=t/j
    J+=t/m*(y/(m+1))/(1-y/(m+1))
    H=(exp_lo(y,m)-1-y)/s
    U=Q('4.5')*pow_upper(s)
    V=Q('1.07')*s+Q('2.3')/(1-b)
    return ((U+V)*(1+J)-Q('.273')*U*H)/exp_lo(Q(s,2),m)

def high(s,K):
    # Unsigned first-kind Stirling coefficients and their weighted total.
    M=4*s+32
    c=[1]+[0]*K
    total=0
    fact=1
    p=1
    ans=Q(0)
    for n in range(1,M+1):
        for k in range(K,0,-1):
            c[k]=(n-1)*c[k]+c[k-1]
        c[0]=0
        total=n*total+(fact if n>=2 else 0)
        debit=total-sum((k-1)*c[k] for k in range(1,K+1))
        assert debit>=0 and (n>K or debit==0)
        p*=s
        ans+=Q(p*debit,n*fact*fact)
        fact*=n
    ans+=Q(p*s*M,fact)/(1-Q(s,M))
    return ans/exp_lo(Q(s),M)

def up(x):return -(-x*10**6//1)

if __name__=='__main__':
    constants()
    for s,bb,K,target in [(102,445,13,46),(138,456,14,249),(180,465,15,409),(240,472,16,535)]:
        b=Q(bb,1000)
        prime_loss=1/exp_lo(Q(s),3*s)
        semi=3*log_bounds((1-b)/b)[1]
        ang=analytic_error(s,b)
        tail=high(s,K)
        lower=1-prime_loss-semi-ang-tail
        print((s,b,K),[up(x) for x in (prime_loss,semi,ang,tail)],lower*10**6//1)
        assert lower>Q(target,1000)
    print('PASS for the arithmetic comparisons. No prime estimate is tested.')
