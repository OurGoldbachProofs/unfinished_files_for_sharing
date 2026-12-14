"""R97d, finite identities only.  No BV, linear-sieve or limiting claim
is inferred from this run.  Toy cutoffs used for actual integer enumeration.
Run with asserts enabled and no dependencies outside the stdlib.
"""
from math import comb, factorial, gcd, isqrt, log, prod
from fractions import Fraction as Q
from hashlib import sha256
assert __debug__

# log 2 < 7/10 (by exp's first five terms)
assert sum(Q(7,10)**i/factorial(i) for i in range(5))>2
assert 8*Q(7,10)/factorial(22)<Q(5,10**21)
def truncated(a,K):
    B=sum((-1)**j*comb(a,j) for j in range(K+1))
    E=comb(a,K+1)
    J=int(a==0)
    assert 0<=J<=B<=J+E
    return B,E,J
tests=0
for a in range(18):
    for b in range(18):
        for k in range(0,14,2):
            for u in range(0,12,2):
                B,E,J=truncated(a,k)
                C,F,K=truncated(b,u)
                assert 0<=B*C-J*K<=E*C+B*F
                tests+=1
for ell10 in range(30,5001):
    ell=Q(ell10,10)
    k1=2*int(ell**2/2)
    k2=2*int(2*ell)
    assert k1%2==k2%2==0
    assert 2+(k1+1)/ell**2+k2+1<=4*ell+5
    assert Q(1,2)-20/ell+(4*ell+5)*2/ell**2==Q(1,2)-12/ell+10/ell**2
print("integer truncations",tests,"two degree checks",ell10-29)

X=1<<17
spf=list(range(2*X+4))
for p in range(2,isqrt(len(spf)-1)+1):
    if spf[p]==p:
        for j in range(p*p,len(spf),p):
            if spf[j]==j: spf[j]=p
def factors(n):
    while n>1:
        yield spf[n]
        n//=spf[n]
def marks(y): return [r for r in range(y+1,y*y+1) if spf[r]==r]
def norm(rs): return sum(Q(1,r-1) for r in rs)
# CRT conditional on k=n+h being a unit mod 2pdr.
def CRT(p,y,small):
    cnt=0
    rs=marks(y)
    for h in (-2,2):
        for mask in range(1<<len(small)):
            ds=[t for j,t in enumerate(small) if mask>>j&1]
            d=prod(ds)
            e=p*d
            phi=(p-1)*prod(t-1 for t in ds)
            assert gcd(h,e)==1
            assert sum(gcd(e*m+h,2*e)==1 for m in range(2))==1
            marked=0
            for r in rs:
                assert gcd(r,e)==1
                assert sum(gcd(e*r*m+h,2*e*r)==1 for m in range(2))==1
                marked+=Q(1,phi*(r-1))
                lifts=[j for j in range(2*r) if gcd(e*r*j+h,2*e*r*r)==1]
                assert len(lifts)==r and sum(j%r==0 for j in lifts)==1
                cnt+=1
            assert marked/norm(rs)==Q(1,phi)
    return cnt
print("CRT marked subrows",CRT(53,7,[3,5,7])+CRT(11,11,[3,5,7]))

# Y=5, C=37 and D=floor(sqrt X/2) are toy values, not the asymptotic
# prescription. Include both top squares and below-C pollution in the tests.
Y=5
C=37
D=isqrt(X)//2
rs=marks(Y)
ay=norm(rs)
def test(n,h,cnt,digest):
    ps=list(factors(n))
    if len(ps)==1: return
    x=[round(10**8*log(p)) for p in ps]
    T=sum(x)
    upper=0
    for i,p in enumerate(ps):
        if (i>0 and p==ps[i-1]) or p<=C or p*p>n: continue
        m=n//p
        rmin=spf[m]
        marked=sum(m%r==0 for r in rs)
        assert marked==len(set(factors(m)).intersection(rs))
        val=(rmin>Y)*(1-marked/ay) if p<=D else int(rmin>C)
        if len(ps)==2:
            assert val==1
            assert i==0
            upper+=1
            f=T**2-max(T-2*x[0],0)**2
            assert f==4*x[0]*x[1]
            cnt[0 if p<=D else 1]+=1
            cnt[2]+=int(m==p)
        else:
            cnt[3]+=int(p<=D and val!=0 and ps[0]<=C)
            cnt[4]+=int(p<=D and val!=0 and any(m%(r*r)==0 for r in rs))
            cnt[5]+=int(p<=D and val!=0 and marked>=2)
        digest.update(("%d %d %s\n"%(n,p,val)).encode())
    if len(ps)==2:
        assert upper==int(ps[0]>C)
        if 5<ps[0]<=43:
            # X>43^3, hence all these prime cofactors exceed p^2.
            p,m=ps
            assert m>p*p and all(m%r for r in marks(p))
            cnt[6]+=1

for h in (-2,2):
    counts=[0]*7
    sha=sha256()
    for n in range(X+1,2*X+1):
        if spf[n+h]==n+h: test(n,h,counts,sha)
    assert all(counts[i] for i in (0,1,3,4,5,6))
    print("true h",h,"main/top/square; below C, r^2, multi; least",*counts,sha.hexdigest())
# For h=2 all p>3 squares have 3|p^2+2. Test squares also without the
# primality condition on the shifted neighbor.
counts=[0]*7
for p in range(isqrt(X)+1,isqrt(2*X)+1):
    if spf[p]==p: test(p*p,0,counts,sha256())
assert counts[2]==counts[1]>0
print("unconditioned squares",counts[2])
