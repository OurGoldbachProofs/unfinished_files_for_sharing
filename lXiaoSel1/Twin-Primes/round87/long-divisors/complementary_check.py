"""LD7: finite algebra on actual prime rows. No asymptotic estimate is tested."""
from array import array
from functools import lru_cache
from math import fsum, log

X=2**18
N=2*X+2
L=log(X)
lam=24773277327036991668622603815959384680789/10**42
spf=array('I',[0])*(N+1)
mu=array('b',[1])*(N+1)
for p in range(2,N+1):
    if not spf[p]:
        for n in range(p,N+1,p):
            if not spf[n]: spf[n]=p
            mu[n]=0 if n//p%p==0 else -mu[n]


def prime(n):
    return n>1 and spf[n]==n


def divs(n):
    out=[1]
    while n>1:
        p=spf[n]
        z=1
        k=len(out)
        while n%p==0:
            n//=p
            z*=p
            out.extend(out[i]*z for i in range(k))
    return out


def log_power(n):
    if n<=1: return 0.0
    p=spf[n]
    while n%p==0: n//=p
    return log(p) if n==1 else 0.0


def cut(num,den):
    k=round(X**(num/den))
    while (k+1)**den<=X**num: k+=1
    while k**den>X**num: k-=1
    return k


# Exact integer endpoints; numerical log only for the test weights.
a,b,c,d=(cut(h,1000) for h in (161,170,206,460))
J,D,B,Q=(cut(h,10000) for h in (4873,4913,5000,5127))
Y=cut(1,10000)
Ydemo=cut(14,100)
def w(p):
    if p>d: return 1.0
    return .5 if a<p<=b or c<p<=d else 0.0


def frac(p):
    return 1.0 if p<=J else lam


def bmix(p):
    if p==1: return -1.0
    if p<=B: return w(p)*frac(p)
    if p<=Q: return 1-lam
    return 0.0


@lru_cache(None)
def coeff(d):
    return -mu[d]+fsum(bmix(a)*mu[d//a]/(1-log(a)/L)
                      for a in divs(d) if prime(a) and bmix(a))


def verify(y,h):
    nr=sem=shift=high=ppowers=both=0
    small=[]
    large=[]
    for n in range(X+1,2*X+1):
        if not prime(n+h) or spf[n]<=y: continue
        nr+=1
        p=spf[n]
        q=n//p
        # Full form with exact pointwise normalization and complementary marks.
        exact=-log_power(n)/log(n)
        for u in divs(n):
            if not prime(u): continue
            m=n//u
            if m==1 or m==u:continue
            z=min(m,u)
            wt=w(z)*(frac(z) if m>u else 1-frac(z))
            exact+=wt*log_power(m)/log(m)
        # Unnormalized (no 1/H); monitor square and higher-power corrections.
        truth= -float(prime(n)) + (w(p) if p<q and prime(q) else 0.0)
        if abs(exact-truth)>1.e-10:
            assert log_power(n)>0 or any(log_power(n//u)>0 and not prime(n//u)
                                  for u in divs(n) if prime(u))
            ppowers+=1
        if p<q and prime(q):
            sem+=1
            if J<p<=B: high+=1
            if p>B: both+=1
            mismatch=abs(bmix(p)+bmix(q)-w(p))>1.e-10
            if mismatch:
                shift+=1
                assert (J<p<=2*(J+1)) or p>B
        # Raw pure-d model equals its divisor-switched full form, even on powers.
        down=up=0.
        for t in divs(n):
            v=coeff(t)*log(n//t)/L
            if t<=D: down+=v
            else:
                if v: assert n//t>y
                up+=v
        direct=fsum(bmix(i)*log_power(n//i)/(L-log(i))
                    for i in divs(n) if (i==1 or prime(i)) and bmix(i))
        assert abs(up+down-direct)<1.e-10
        small.append(down)
        large.append(up)
    assert high and both and shift and ppowers
    print("Y floor, h, rows, pq, high, both, mismatch, powers:",
          y,h,nr,sem,high,both,shift,ppowers)
    print("raw short / long before H:", round(fsum(small),8),round(fsum(large),8))


if __name__=="__main__":
    assert __debug__
    print("X/J/D/B/Q",X,J,D,B,Q)
    for yy in (Y,Ydemo):
        for h in (2,-2):
            verify(yy,h)
