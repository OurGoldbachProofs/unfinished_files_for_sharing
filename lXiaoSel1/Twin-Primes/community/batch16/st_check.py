"""Small exact checks for ST, its use, and FP stress. No external calls."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, isqrt, prod

def subsets(xs,d):
    return tuple(map(frozenset,combinations(xs,d)))

def E(a,S):
    S=frozenset(S)
    return sum((v for T,v in a.items() if S<=T),F(0))
st=graph=proj=0
for m in range(3,9):
    for K in range(3,m+1):
        slots=range(m)
        masks=subsets(slots,K)
        r=K-1
        for d in range(1,m):
            for eps in map(F,[0,'1/4','2/3',1]):
                V=eps*comb(d,r)
                if d<r or eps==1:
                    t=d
                    f=F(0)
                else:
                    t=max(j for j in range(r-1,d) if comb(j,r)<=V)
                    f=(V-comb(t,r))/comb(t,r-1)
                    for j in range(d+1):
                        lhs=comb(j,r)-comb(t,r)-(j-t)*comb(t,r-1)
                        assert lhs>=0 and (lhs==0)==(j in (t,t+1))
                a={}
                for l,w in [(t,1-f),(t+1,f)]:
                    if w:
                        for H in subsets(range(1,d+1),l):
                            a[H|{0}]=w/comb(d,l)
                assert sum(a.values())==1 and max(E(a,[i]) for i in slots)<=1
                assert max(E(a,S) for S in masks)<=eps
                assert sorted([E(a,[0,i]) for i in range(1,m)],reverse=True)[d-1]==(t+f)/d
                st+=1
        for cycle in (0,1):
            s=min(K-1,2 if cycle and m>3 else m)
            edges={S for S in subsets(slots,2) if not cycle or (max(S)-min(S)) in (1,m-1)}
            cliques=[S for S in subsets(slots,s) if all(B in edges for B in subsets(S,2))]
            a={S:F(m,s*len(cliques)) for S in cliques}
            deg=2 if cycle else m-1
            assert all(E(a,[i])==1 for i in slots)
            assert all(E(a,S)==0 for S in masks)
            assert all(E(a,B)==(F(s-1,deg) if B in edges else 0) for B in subsets(slots,2))
            graph+=1
        # Any energy is a nonnegative sum of these basis contributions.
        for l in range(m+1):
            for T in subsets(slots,l):
                a={T:1}
                assert sum(E(a,[0,j]) for j in range(1,m)) <= (K-2)*E(a,[0])+sum(E(a,S) for S in masks if 0 in S)
                proj+=1
print("ST sharp/graphs/component inequality",st,graph,proj)
# Exact triangle * residue kernel on a rational log-lattice (not prime logs).
points=[(i%6,(i*i+3*i)%22,i%9-4) for i in range(27)]
bins=0
for Q in range(1,8):
    for w in range(1,16):
        z=0
        for a in range(w):
            D={}
            for r,x,u in points:
                b=(r%Q,(x+a)//w)
                D[b]=D.get(b,0)+u
            z+=sum(s*s for s in D.values())
        assert z==sum(u*v*max(w-abs(x-y),0) for r,x,u in points for s,y,v in points if (r-s)%Q==0)
        bins+=1
primes=[p for p in range(2,121) if all(p%j for j in range(2,isqrt(p)+1))]
for Q in range(1,121):
    ls=[p for p in primes if p>3 and Q%p==0]
    G=prod(F(p-1,p-2) for p in ls)
    P=prod(F(p-3,p-1) for p in ls)
    assert F(2,3)<=P*G*G<=1
    units=[x for x in range(Q) if gcd(x,Q)==1]
    assert sum(gcd((6*x)**2-1,Q)==1 for x in units)==P*len(units)
stress=0
for p in [F(j,20) for j in range(11)]:           # plus marginal
    for r in [F(j,20) for j in range(11)]:       # minus marginal
        # rows are (plus,minus) masses conditional on the block fair bit
        plus={(1,1):2*p*r,(1,0):2*p*(1-r),(0,0):1-2*p}
        minus={(0,1):2*r*(1-p),(0,0):1-2*r*(1-p)}
        assert all(sum(a.values())==1 and min(a.values())>=0 for a in (plus,minus))
        assert all(sum(v*x**i*y**j for a in (plus,minus) for (x,y),v in a.items())==2*p**i*r**j for i,j in [(0,1),(1,0),(1,1)])
        assert sum(v*y for (x,y),v in plus.items())==2*p*r
        stress+=1
print("triangle identities, CRT moduli, FP marginals",bins,120,stress)
# Distinct toy sample, not a test of limiting density.
def prime(n):
    if n<2:return False
    if n in (2,3):return True
    if n%2==0 or n%3==0 or pow(2,n-1,n)!=1:return False
    return all(n%d and n%(d+2) for d in range(5,isqrt(n)+1,6))
b,h,c,Q=1019,1237,503,30
assert all(prime(n) for n in (b,h,c))
def toy():
    T=[(i*j,i,j) for i in range(23,98) for j in range(101,450) if prime(i) and prime(j)]
    for u,i,j in T:
        n=6*b*h*c*u
        if gcd(n+1,Q)>1 or not prime(n-1):continue
        for v,s,t in T:
            if s==i or t==j or (u-v)%Q or 50*abs(u-v)>min(u,v):continue
            z=6*b*h*c*v+1
            if prime(z):
                assert (z-(n-1)-2)%(6*b*h*c*Q)==0 and abs(z-(n-1))>=6*b*h*c*Q-2
                return (u,i,j,v,s,t,n-1,z)
ans=toy()
assert ans
print("toy u,i,j,v,s,t,p,p'",ans)
