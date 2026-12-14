"""R97h. Exact directed area bounds, then a finite algebra/reindex check.
No input files, no network.  Python 3.9+; run without -O."""
from fractions import Fraction as Q
from math import isqrt, lcm, prod
from functools import lru_cache
from hashlib import sha256
assert __debug__
N, S = 6000, 10**13

def ceildiv(a,b):
    assert b > 0
    return -(-a//b)

def upper_log(a,b):
    """S times a rational upper bound for log(a/b), rounded up."""
    assert 0 < b <= a
    t = Q(a-b,a+b)
    u = 2*(sum(t**j/j for j in range(1,32,2)) + t**33/(33*(1-t*t)))
    return ceildiv(S*u.numerator,u.denominator)

def lower(i,j):
    # S times a lower endpoint for R(x,y), rounded down
    return 4*S*(N-i-1)//(j+1) if (N-2*i)**2 <= 64*j*(j+1) else 256*S*(N-i-1)*j//(N-2*i)**2

def upper(i,j):
    return ceildiv(4*S*(N-i),j) if j and (N-2*i-2)**2 <= 64*j*(j+1) else ceildiv(256*S*(N-i)*(j+1),(N-2*i-2)**2)

def cert():
    assert N % 8 == 0
    A = 2*S+16*(upper_log(4,3)-S//4)
    cost = [A+upper_log(57*N,31*N-100*(t+2)) for t in range(N//4)]
    P = [0]*4
    neg = net = total = ct = 0
    for i in range(N//8):
        for j in range(i,N//4-i):
            ct += 1
            t = i+j
            # Cell area = 1/R.  A diagonal cell and a slanted cut can't
            # coincide because N/4 is even.
            R = N*N*(1+(i==j))*(1+(t+1==N//4))
            v = 3 if 100*(t+2)>17*N else (2 if 15*(t+2)>2*N else (1 if 15*t>=N else 0))
            c = (530,605,461,336)[v]
            lo = lower(i,j)+lower(j,i)-8*S
            hi = upper(i,j)+upper(j,i)-8*S
            assert lo <= hi
            h = N//2-t-2
            P[v] += max(0,lo)*c*N//(R*1000*(N-t))
            neg += ceildiv(max(0,-lo)*2*N,R*h)
            net += ceildiv(max(0,hi)*2*N,R*h)
            total += ceildiv(max(-lo,hi)*8*N*cost[t],R*h*S)
    print('mesh; nonempty; scale',N,ct,S)
    print('A-D lower',*P,'negative upper',neg)
    print('paid lower; net upper; expanded absolute upper',sum(P)-neg,net,total)
    assert 10000*(sum(P)-neg)>2419*S and 100*net<326*S and total<56*S

def factors(n):
    v=[]
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            n//=p
            v.append(p)
    if n>1:v.append(n)
    return v

def toy():
    # Choose a common small Z to exercise the incidence identity exactly.
    # These stand-ins do NOT simulate the asymptotic signed estimate.
    Z,Y=29,43
    P=[r for r in range(3,120) if factors(r)==[r]]
    @lru_cache(None)
    def kernel(d):
        ell=next(p for p in P if d%p)
        # For Z=29, odd squarefree integers need not all be prime.
        def b(x):return Q(1,prod(p-2 for p in factors(x)))
        J=[j for j in range(1,Z+1,2) if len(set(factors(j)))==len(factors(j))
           and all(d*ell%r for r in factors(j))]
        H=sum(map(b,J))
        a={j:(-1)**len(factors(j))*b(j)*prod(p-1 for p in factors(j))*sum(b(t) for t in J
            if j*t<=Z and all(j%r for r in factors(t)))/H for j in J}
        assert a[1]==1 and max(map(abs,a.values()))==1
        phi=lambda m:prod(p-1 for p in factors(m))
        gram=sum(a[i]*a[j]/phi(lcm(i,j)) for i in J for j in J)
        assert gram==1/H and gram-(ell-1)*sum(a[i]*a[j]/phi(ell*lcm(i,j)) for i in J for j in J)==0
        return lambda m:(1-(ell-1)*int(m%ell==0))*sum(v for j,v in a.items() if m%j==0)**2
    # A concrete n with h true, n/pq having order 1,2,3,4.
    prime=lambda n:n>=2 and all(n%j for j in range(2,isqrt(n)+1))
    from itertools import combinations_with_replacement
    hits, terms, doublets = [0]*8,{},{}
    for d in [5*7,5*11,7*11,13*17,17*23,19*31,47*53]:
        p,q=factors(d)
        C=kernel(d)
        R={r:(C(r),kernel(d*r)) for r in P if r<=Y and d%r}
        assert 3 in R
        for k in range(1,5):
            for v in combinations_with_replacement([r for r in P if r<=53],k):
                if v[-1]<=Y: continue
                m=prod(v)
                n=d*m
                row=C(m)-sum(a*J(m//r) for r,(a,J) in R.items() if m%r==0)
                if k<=2:assert row==int(v[0]>Y or d%v[0]==0)
                if len(set(v+(p,q)))!=len(v)+2:continue
                # bit-length f, common toy level for all square kernels
                x,y=Q(p.bit_length(),n.bit_length()),Q(q.bit_length(),n.bit_length())
                apq=8*x*y-4*x*(1-x)*kernel(p)(q)-4*y*(1-y)*kernel(q)(p)
                for a,h in enumerate((-2,2)):
                    if prime(n+h):
                        hits[4*a+k-1]+=1
                        terms[n,h]=terms.get((n,h),0)-apq*row
                        doublets[n,h]=doublets.get((n,h),0)-apq*C(m)
                        for r,(z,J) in R.items():
                            if m%r==0:doublets[n,h]+=apq*z*J(m//r)
    assert terms==doublets and min(hits)>0
    print('true +/- hits, counting marked pairs by cofactor order',*hits)
    print('distinct n,h;',len(terms),'digest',sha256(str(sorted(terms.items())).encode()).hexdigest())

if __name__=='__main__':
    cert()
    toy()

