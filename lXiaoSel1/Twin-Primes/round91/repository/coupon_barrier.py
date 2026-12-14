"""R91r-C. Rational endpoint coefficients; finite permutation checks."""
from fractions import Fraction as F
from itertools import permutations
from math import factorial, comb
from cycle_barrier import mass, cap, interval

def density(N,a):
    # Integral over a fixed pair when pair-sum approaches a from the left.
    s=1-a
    terms=[(a/2)*s**(N-3)]
    for i in range(1,N-1):
        j=(s**(N-2)-max(0,s-i*a/2)**(N-2))/(i*(N-2))
        terms.append((-1)**i*comb(N-2,i)*j)
    d=2*(N-1)*(N-2)*sum(terms)
    assert 0 < d <= (N-1)*(N-2)*a*s**(N-3)
    return d

def verify(n):
    # For each l, by permutation symmetry mark the l smallest indices.
    sums={r:[0]*n for r in (-1,1,2)}
    for pi in permutations(range(n)):
        seen=set()
        k=0
        for i in range(n):
            if i not in seen:
                j=i;k+=1;last=i
                while j not in seen:
                    seen.add(j);j=pi[j]
        for l in range(last+1,n+1):
            for r in sums:
                sums[r][l-1]+=(-r)**k
    values={r:[F(w,factorial(n-1)) for w in vec] for r,vec in sums.items()}
    assert values[-1]==list(range(1,n+1))
    assert values[1]==[-1]+[0]*(n-1)
    assert values[2]==[-2,2]+[0]*(n-2)
    return n,factorial(n)

def calc(tau):
    a=1-tau
    weights={9:F(218362331,1891607760),10:F(1589397,37531900)}
    assert all(0<=sum(w*cap(n,k) for n,w in weights.items())<=2 for k in range(2,11))
    D=2*sum(w*mass(n,a) for n,w in weights.items())
    R=1/(1+D)
    c=2*a*R*sum(w*comb(n,2)*density(n,a) for n,w in weights.items())
    print('tau',tau,'(times 10^12): Delta,1-R,1-R^2,c',*(interval(v) for v in (D,1-R,1-R*R,c)))
    print('d9,d10 (times 10^12):',interval(density(9,a)),interval(density(10,a)))
    return D,1-R,1-R*R,c

if __name__=='__main__':
    assert __debug__
    print('n, permutations checked',*[verify(n) for n in range(2,9)])
    assert F(207,389)<F('.533') and F('.467')**2 < F('.24')
    for t in (F('.510'),F('.533'),F('.6')):
        calc(t)

