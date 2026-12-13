"""Finite replay for PC. Exact integer arithmetic, no imports from project."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from functools import lru_cache
assert __debug__

@lru_cache(None)
def orders(k,l):
    return [tuple(n in ids for n in range(k+l)) for ids in combinations(range(k+l),k)]

def score(p,q,B,s):
    i=j=z=0
    for first in s:
        if first:
            z+=p[i]*B[j]
            i+=1
        else:
            z+=q[j]*B[i]
            j+=1
    assert i==len(p) and j==len(q)
    return z

def opt(B,k,a):
    return tuple(min(a,B[i])-min(a,B[i-1]) for i in range(1,k+1))

def prices(k,a):
    if k==0:
        assert a==0
        yield ()
    else:
        for div in combinations_with_replacement(range(a+1),k-1):
            seq=(0,*div,a)
            yield tuple(t-s for t,s in zip(seq[1:],seq[:-1]))

def main():
    B=[j*(j-1) for j in range(8)]; A=[6*max(k-2,0) for k in range(8)]
    n=0
    for k,l in product(range(8),repeat=2):
        p,q=opt(B,k,A[k]),opt(B,l,A[l])
        for s in orders(k,l):
            assert score(p,q,B,s)>=A[k]*A[l]
            n+=1
    assert n==comb(16,8)-1 and opt(B,7,A[7])==(0,2,4,6,8,10,0)
    print('through length 7',n)
    # Each length-k candidate must work vs a length-3 contact and the
    # contact must itself be feasible. We check both directions. All p
    # and all cost lists have entries in integer units.
    ct=cc=0
    for B1,B2,B3 in combinations_with_replacement(range(5),3):
        B=(0,B1,B2,B3)
        if not B3: continue
        q=opt(B,3,B3)
        for k in range(4):
            for a in range(B[k]+1):
                star=opt(B,k,a)
                for p in prices(k,a):
                    cap=all(sum(p[:i])<=B[i] for i in range(k+1))
                    ok=all(score(p,q,B,s)>=a*B3 for s in orders(k,3))
                    assert ok==cap
                    ct+=1
                    if not cap:continue
                    for c in combinations_with_replacement(range(-2,3),k):
                        diff=sum((x-y)*d for x,y,d in zip(p,star,c))
                        rhs=sum((sum(star[:i])-sum(p[:i]))*(c[i]-c[i-1]) for i in range(1,k))
                        assert diff==rhs and rhs>=0
                        ties=all(c[i]==c[i-1] or sum(p[:i])==sum(star[:i]) for i in range(1,k))
                        assert (rhs==0)==ties
                        cc+=1
    print('contact',ct,'cost cases',cc)
    # Twice the units in the paper no-contact counterexample.
    B=(0,2,8)
    for P,expected in [((3,1),[16,16,16,16,32,32]),((4,0),[8,8,8,8,32,32])]:
        assert sorted(score(P,P,B,s) for s in orders(2,2))==expected
    print('no-contact examples 12')
if __name__=='__main__':main()
