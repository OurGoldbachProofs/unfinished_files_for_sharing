"""LD69. Formal slice countertest; no prime data, no pseudo-prime sequence."""
from fractions import Fraction as F
from math import prod,factorial
from collections import Counter
from reclaim52 import floor_rough, rough, K, DEN, lg,down,up

def parts(n,lo):
    if n==0:yield ();return
    for v in range(lo,n//2+1):
        for u in parts(n-v,v):yield (v,)+u
    if n>=lo:yield (n,)
def mass(x):
    return F(1,prod(x)*prod(factorial(k) for k in Counter(x).values()))

def check_gram():
    cnt=0
    for n in range(1,21):
        # T basis for the n lattice bins, solved on the full and both parity slices.
        U=[[0]*n for _ in range(n)]; V=[[0]*n for _ in range(n)]
        for row in parts(n,1):
            w=mass(row); a=[1]*n
            for e in row:
                for i in range(n-1,e-1,-1):a[i]-=a[i-e]
            sig=(-1)**len(row)
            for i in range(n):
                assert a[i]==-sig*a[n-1-i]
                for j in range(i+1):
                    U[i][j]+=w*a[i]*a[j]
                    V[i][j]+=sig*w*a[i]*a[j]
            cnt+=1
        for i in range(n):
            for j in range(i+1):
                assert U[i][j]==(i==j) and V[i][j]==-(i+j==n-1)
    print("full+signed bin Gram, partitions",cnt)

def check_long():
    cnt=0; ks=0
    for n in (18,24,32):
        for lo in range(3,6):
            # Deterministic piecewise polynomial substitute, vanishing at half.
            def f(t):return F(max(0,47*n-100*t)**2,(47*n)**2)
            R2={():F(1)}; C={():F(-1)}
            U=[F(1)];V=[F(1)];Cq=[F(-1)];Fq=[F(0)]
            for m in range(1,n+1):
                U.append(F());V.append(F());Cq.append(F());Fq.append(F())
                for row in parts(m,lo):
                    w=mass(row)
                    sub=[()]
                    for e in row:sub+=[a+(e,) for a in sub]
                    R2[row]=sum((-1)**len(a)*f(sum(a)) for a in sub)**2
                    sig=(-1)**len(row)
                    C[row]=sig*(sum(R2[t] for t in sub)-2)
                    assert sum(C[t] for t in sub)==sig*R2[row]
                    U[m]+=w;V[m]+=sig*w;Cq[m]+=C[row]*w;Fq[m]+=sig*R2[row]*w
                    cnt+=1
                assert m*U[m]==sum(U[:max(0,m-lo+1)])
                assert m*V[m]==-sum(V[:max(0,m-lo+1)])
                assert Cq[m]==-V[m]+sum(Fq[t]*V[m-t] for t in range(1,m+1))
            prices=[F(0)]*(n+1); full=F(0)
            for row in parts(n,lo):
                if len(row)%2:continue
                sub=[()]
                for e in row:sub+=[a+(e,) for a in sub]
                w=2*mass(row)
                for t in sub:prices[sum(t)]+=w*C[t]
                full+=w*R2[row]
            assert sum(prices)==full
            for k in range(n+1):
                assert prices[k]==Cq[k]*(U[n-k]) + sum(
                    mass(row)*C[row]*(-1)**len(row)*V[n-k] for row in parts(k,lo))
                ks+=1
    print("rough labelled subsets and complementary masses",cnt,ks)

def screens():
    B=F(1,5)
    c4=(1-4*B)**3/(24*6*B**4)
    hi=2*(2*lg(F(2),True)+c4)
    lo=2*(lg(F(10000-3050,2*3050))+lg(F(2)))
    tot=0
    for i in range(2000,3051):
        x=F(i,10000)
        b=2*(lg((1-x)/(2*x))+lg(F(2))) if x<F(1,3) else 2*lg((1-x)/x)
        assert b>F(floor_rough(i),DEN)
        if i<=2790:assert b>rough(x)
        tot+=1
    assert hi<K and lo>F(164,100)
    print("Y upper, semi lower times 1e12; rows",up(10**12*hi),down(10**12*lo),tot)
if __name__=="__main__":
    check_gram()
    check_long()
    screens()
