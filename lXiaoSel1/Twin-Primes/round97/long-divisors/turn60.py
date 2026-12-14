"""LD60: finite equalities, integer exponents. Not an asymptotic test."""
from math import gcd
from random import Random

def grid():
    den=10**9; h=den//2; a=den//10**5; chi=den//500
    n=a//16
    tests=slot=whole=0
    for i in range(a//32):
        b=max(2*i-64,0)
        assert b<chi
        # integer exponents measured in c; endpoint checks use closed outer bins
        for r in (0,b//2,b):
            for k in (h-i-1,h-i):
                if i>32:
                    assert 2*(h-k)-r >= 64
                assert k+r <= h+i
                assert 49*den//100 <= h+i-r <= h+i+1-r <= 51*den//100
                assert (h+i+1-r)-(h+i-r)==1
                tests+=1
        assert (2*i+66)-130 <= b
        for x in [0,chi//2,chi,3*chi//2,2*i+64,2*i+66]:
            for y in (h+i,h+i+1):
                j=h-y+x//2
                if j<32: continue
                e=4*min(n,j//16)+6
                z=y-x+e
                assert 2*e<=min(j,a)
                assert x+2*z<=den-j
                assert 12*x+7*z<388*den//100
                assert 20*x+19*z<997*den//100
                slot+=1
        rng=Random(i)
        for reps in range(20):
            # integer weights 11...99 in units c/10, all >c
            t=10*(2*i+66)-1
            primes=[]
            while t>=11:
                v=rng.randint(11,min(99,t))
                primes.append(v);t-=v
            rng.shuffle(primes)
            assert sum(primes[130:])<=10*b
            whole+=1
    print("grid transpose/Maynard/removals",tests,slot,whole)

def sieve(N):
    spf=list(range(N+1))
    for i in range(2,N+1):
        if spf[i]!=i: continue
        if i*i>N: break
        for j in range(i*i,N+1,i):
            if spf[j]==j:spf[j]=i
    return spf

def replay():
    X=1<<16
    spf=sieve(2*X+2)
    R=3; Y=5
    omega=[0]*(2*X+1)
    g=[1]*(2*X+1)
    def divisors(n):
        ds=[1]
        while n>1:
            p=spf[n];j=len(ds);power=1
            while n%p==0:
                n//=p;power*=p
                ds.extend(ds[k]*power for k in range(j))
        return ds
    for n in range(2,2*X+1):
        p=spf[n];u=n//p
        omega[n]=omega[u]+1
        g[n]=g[u]*(R-1 if u%p else R)
    for n in range(1,30001):
        assert sum(g[d] for d in divisors(n))==R**omega[n]
    for h in (-2,2):
        stats=[0]*7
        Q=(256,330,512,810,1200)
        cap=(1,7,13,55)
        for n in range(X+1,2*X+1,2):
            if spf[n]<=Y or spf[n+h]!=n+h:continue
            stats[0]+=1
            ds=divisors(n)
            ledger={}
            for l,u,B in zip(Q,Q[1:],cap):
                lhs=sum(g[r] for t in ds if l<t<=u for r in divisors(t) if r<=B)
                rhs=approx=0
                for k in ds:
                    actual=(k*u>=n and k*l<n)
                    approx_k=(k*u>=X and k*l<X)
                    if not (actual or approx_k):continue
                    if actual!=approx_k:
                        assert X<=k*u<2*X or X<=k*l<2*X
                        stats[4]+=1
                    for r in ds:
                        if r>B or n%(k*r):continue
                        if actual:
                            rhs+=g[r]
                            stats[1]+=1
                            stats[2]+=int(r>1)
                            stats[3]+=int(gcd(k,r)>1)
                        if approx_k:
                            approx+=g[r]
                            ledger[k*r]=ledger.get(k*r,0)+g[r]
                assert lhs==rhs
                stats[5]+=lhs
                stats[6]+=approx
            assert all(mass<=R**omega[z] for z,mass in ledger.items())
        assert min(stats)>0
        print("shift",h,"rows/pairs/labels/shared/edge/true/moved",*stats)
if __name__=="__main__":
    grid();replay()
