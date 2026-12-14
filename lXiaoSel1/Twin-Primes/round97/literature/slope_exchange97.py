"""R97-L12. Exact finite identities; illustrative scaled exponents, not prime statistics."""
from math import comb, factorial, prod, exp, log, sin, pi
from fractions import Fraction as Q
from collections import Counter
from functools import lru_cache
from itertools import combinations
assert __debug__
c=Counter()
# In the n-th power, only positive compositions of n into j parts survive
# the j-th finite difference. At s=1 simplex integration gives n/j!.
@lru_cache(None)
def comps(n,j):
    if not j:return Q(n==0)
    return sum(comps(n-v,j-1)/v for v in range(1,n-j+2))
poly=[Q(1)]
for n in range(1,25):
    poly=[(b-(n-1)*a)/n for a,b in zip(poly+[0],[0]+poly)]
    for j in range(1,n+1):
        assert (-1)**j*comps(n,j)/factorial(j)==(-1)**n*poly[j]
        c['beta-monomial']+=1
# Formal unit 1/N. On a core no trigger occurs, at limiting tent weights.
N=100000
@lru_cache(None)
def subsets(m):
    return tuple(j for j in range(m+1) if not (j & ~m))
def sig(m):return (-1)**m.bit_count()
def run(gam,r,ys):
    q=N//2-r
    wt=(q,)+ys
    M=(1<<len(wt))-1
    assert gam*r>sum(ys) and 0<r<=N//50
    allm=range(M+1)
    v=[sum(w for i,w in enumerate(wt) if j>>i&1) for j in allm]
    u=[gam*r-(t-q) if j&1 else N//2-t for j,t in enumerate(v)]
    def W(e,j):
        return sum(sig(a)*max(Q(0),1-Q(4*v[a],u[e])) for a in subsets(j))**2
    def cc(e,j):
        # Direct signed lcm expansion of the inner square.
        data=[(a,sig(a)*max(Q(0),1-Q(4*v[a],u[e]))) for a in subsets(j)]
        return sum(w*t for a,w in data for b,t in data if a|b==j)
    def source(j):
        return sig(j)*(max(0,N-2*v[j])**2-(v[j]<=N//2)*N*N)
    A={0:0}
    for d in range(1,M+1):
        A[d]=source(d)-sum(A[e]*cc(e,d^e) for e in subsets(d)[1:-1])
        b=sum(source(e) for e in subsets(d))-sum(A[e]*W(e,d^e) for e in subsets(d)[1:-1])
        assert A[d]==b
        if d&1:
            E=d^1
            delta=sum(sig(e)*(N*N*(v[e]<=r)-4*max(0,r-v[e])**2) for e in subsets(E))
            B=delta-sum(A[e|1]*W(e|1,E^e) for e in subsets(E)[:-1])
            assert A[d]==B
            c['over-root' if v[d]>N//2 else 'below-or-at']+=1
for gamma in (Q(1),Q(3,2),Q(199,100)):
    for r in (300,600,1200,2000):
        for parts in ((7,17),(19,66,80),(50,70,80),(1,50,56,90),(2,10,19,25),(17,88,89,99)):
            ys=tuple(y*r//200 for y in parts)
            if sum(ys)<gamma*r:run(gamma,r,ys)
# Arithmetic of three budgets, and the sharp source change of variable.
for gamma in (Q(1),Q(3,2),Q(199,100),Q(999999,500000)):
    for j in range(1,201):
        r=Q(j,10000);vx=Q(1,2)-r
        for h in (1,3,5,7,9):
            u=gamma*r*h/10
            w=gamma*r-u/2
            assert w+2*vx<=1-(2-gamma)*r
            assert 12*w+7*vx<=Q('3.84') and 20*w+19*vx<=Q('9.92')
            c['Maynard']+=1
            a=gamma-1-u/r
            if a>0:
                assert r*r/(u*vx*(gamma*r-u))==2/((a+1)*(gamma-1-2*u-a))
                c['jacobian']+=1
# Rational comparison for the exponential rates (atanh series and positive tail).
def lbub(x):
    z=(Q(x)-1)/(Q(x)+1)
    s=sum(2*z**j/j for j in range(1,75,2))
    return s,s+2*z**75/(75*(1-z*z))
a=lbub(Q(4,3))[0]
assert a/6-Q('6.5')/160>Q(1,320)
assert a-lbub(Q(10,3))[1]/6-(Q('6.5')+Q(1,3))/160>Q(1,320)
assert 4*Q(4,3)*(4-12*a)<Q('3.5')
assert c['over-root']>0
print(dict(c))
print('illustrative limits',2-4*log(25/24)+.16,1-4*log(25/24)+.16)

