"""LD3. Lower Darboux certificate + rank and true shifted-prime finite examples."""
from fractions import Fraction as F
from math import log, fsum, pi, isclose
from cmath import exp
from ledger_check import mu, factors, prime
U=10**30

def bound(lower, grid=6000,kmax=16):
    """Lower: distinct bins. Upper: allow repetitions, ignore 1/j! in repeated bins."""
    assert grid%1000 == 0
    gate=622*grid//1000
    cross=524*grid//1000
    stop=610*grid//1000
    low=5*grid//1000
    a=[[0]*(stop+1) for k in range(kmax+1)]
    a[0][0]=U
    hit=[0]*(kmax+1)
    for i in range(gate//3-int(lower),low-1,-1):
        for k in (range(kmax-1,-1,-1) if lower else range(kmax)):
            left=a[k]; right=a[k+1]
            hi=min(gate-3*i-(3+k)*lower,stop-i-(k+1)*lower)
            if hi<0: continue
            for s in range(k*i,hi+1):
                if not left[s]: continue
                w=left[s]//(i+1) if lower else (left[s]+i-1)//i
                if (s+i >= cross if lower else s+i+k+1>cross):
                    hit[k+1]+=w
                right[s+i]+=w
    print("grid",grid,"counts",hit)
    print('lower' if lower else 'upper',sum(hit[::2]),sum(hit[1::2]),'den',U)
    print("even",sum(hit[::2])/U,"odd",sum(hit[1::2])/U)
    return sum(hit[::2]),sum(hit[1::2])

def toy(n):
    """Integer stand-in for prefix conditions with tiny artificial thresholds."""
    ps=sorted(factors(n),reverse=True)
    a=1
    for j,p in enumerate(ps):
        if p <= 5 or a*p**3>200000: return 0
        a*=p
        remain=n//a
        if remain<=5 and remain%2:
            return int(100<a<=2000)
    return 0

def check():
    # Prefix and sieve sign on a genuinely displaced-prime finite interval.
    x=20000
    tags=[d for d in range(1,2*x+1,2) if mu[d] and toy(d)]
    assert tags
    for h in (-2,2):
        pos=neg=0
        for d in tags:
            for m in range(x//d+1,2*x//d+1):
                if prime(d*m+h):
                    if mu[d]>0: pos += log(m)
                    else: neg += log(m)
        by_point = fsum(log(n//d)*mu[d] for n in range(x+1,2*x+1)
              if prime(n+h) for d in tags if n%d==0)
        assert isclose(pos-neg,by_point,rel_tol=1e-10)
        print("toy",h,len(tags),"positive",pos,"negative",neg,"net",by_point)
    # Fourier step at 2J, ranks in 0..J-1; zero retained and no wrap.
    J=16
    e=lambda k:exp(1j*pi*k/J)
    hat=[sum(e(-t*j) for j in range(J))/(2*J) for t in range(2*J)]
    for i in range(J):
        for j in range(J):
            assert abs(sum(hat[t]*e(t*j)*e(-t*i) for t in range(2*J))-(i<=j))<1e-11
    assert F(524,1000)>F(11,21)
    assert F(610,1000)+3*F(4,1000)<F(624,1000)
    print("rank/endpoint checks OK")

if __name__=="__main__":
    check()
    lo=bound(True)
    hi=bound(False)
    assert lo[0]*10**6 > 47121*U and lo[1]*10**6 > 47669*U
    assert all(a<=b for a,b in zip(lo,hi))