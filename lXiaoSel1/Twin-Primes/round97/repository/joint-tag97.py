"""R97r-T. Finite checks of kernel identities, not of large-sieve saves."""
from collections import Counter,defaultdict
from itertools import combinations
from math import gcd,isqrt,prod
from fractions import Fraction as F

def primes(n):
    s=bytearray(b'\x01')*(n+1)
    s[0]=s[1]=0
    for j in range(2,isqrt(n)+1):
        if s[j]: s[j*j::j]=b'\x00'*((n-j*j)//j+1)
    return s

def divisors(m):
    return [j for j in range(1,m+1) if m%j==0]

def mu(m):
    sign=1
    for j in range(2,m+1):
        if m%j==0:
            m//=j
            if m%j==0: return 0
            sign=-sign
        if m==1: return sign
    return sign

R=127
P=180
ph=[sum(gcd(i,m)==1 for i in range(m)) for m in range(R+1)]
D={r:divisors(r) for r in range(1,R+1,2)}
K={r:[sum(mu(r//d)*ph[d] for d in D[r] if a%d==0) for a in range(r)] for r in D}
s=primes(512)
ps=[p for p in range(P+1,2*P+1) if s[p]]
qs=[q for q in range(128,500) if s[q]]
assert len(qs)<=128

def kernel():
    nums=Counter()
    # K_r(x-y) for units equals sum over primitive chars chi(x)conj chi(y).
    for d,ds in D.items():
        if d==1: continue
        for p in ps:
            if gcd(d,p)>1: continue
            for h in (2,-2):
                # make a separate endpoint choice depending on row and sign
                Q=qs[(p*d+h)%19:21+(p+d-h)%23]
                assert all(q>R for q in Q)
                left=ph[d]*sum((p*q-h)%d==0 for q in Q)-len(Q)
                right=sum(K[r][(p*q-h)%r] for r in ds if r>1 for q in Q)
                assert left==right
                nums['lift']+=1
    for r in D:
        if r==1: continue
        units=[i for i in range(r) if gcd(i,r)==1]
        for h in (2,-2):
            # balanced split of the ordered prime list: algebra only
            vals=[[K[r][(q*i-h)%r] for q in qs] for i in units]
            for width in (1,2,4,8,16,32,64,128):
                for j in range(0,len(qs),width):
                    Q=qs[j:j+width]
                    # adjoint projection and bound for the repeated unit classes
                    rows={i:sum(v[j:j+width]) for i,v in zip(units,vals)}
                    l2=sum(f*f for f in rows.values())
                    rhs=ph[r]*sum(K[r][(x-y)%r] for x in Q for y in Q)
                    assert l2==rhs
                    amp=sum(abs(rows.get(p%r,0)) for p in ps)
                    assert r*amp**2<=P*(r+P)*l2
                    nums['parseval']+=1
    return dict(nums)

def tags():
    X=2**18
    pr=primes(2*X+2)
    ts=(3,5,7,11,13,17)
    # a=(.5-log_X(t))/4.  Thresholds by exact integer powers.
    R0={t:[r for r in range(3,17) if pr[r] and r!=t
           and t*t*r**8>X>=t*t*r**4] for t in ts}
    out={}
    for h in (2,-2):
        rows=Counter()
        chk=Counter()
        z=Counter()
        for p in range(2,isqrt(X)+1):
            if not pr[p] or p**1000<=X**143: continue
            for q in range(max(p,X//p)+1,(2*X)//p+1):
                if not pr[q]: continue
                n=p*q-h
                if not X<n<=2*X: continue
                for t in ts:
                    if n%t: continue
                    hit=[r for r in R0[t] if (n//t)%r==0]
                    z[len(hit)]+=1
                    # The only possible nonconstant odd ramp term is at 3;
                    # split by the presence of this term, so each basis mass
                    # (both 1 and its fixed real-weight correction) is exact.
                    key=t,p,(2*n>3*X),bool(3**8*t*t<X and (n//t)%3==0)
                    j=len(hit)
                    rows[key,0]+=1
                    rows[key,1]+=j
                    rows[key,2]+=j*j
                    chk[key,0]+=1
                    chk[key,1]+=sum(n%(t*r)==0 for r in R0[t])
                    chk[key,2]+=sum(n%(t*r)==0 for r in R0[t])+2*sum(
                        n%(t*r*s)==0 for r,s in combinations(R0[t],2))
        assert rows==chk and z[1] and z[2]
        out[h]=(len(rows)//3,dict(sorted(z.items())))
    return out

if __name__=='__main__':
    print('primitive:',kernel())
    print('ordered tags:',tags())

