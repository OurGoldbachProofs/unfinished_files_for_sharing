"""R97-L4. Exact discrete-log-weight test of the two switching identities.
Toy T, additive bit lengths; not an asymptotic experiment.
"""
from collections import Counter
from math import isqrt
assert __debug__
X=1<<16
N=2*X+2
P=list(range(N+1))
for p in range(2,isqrt(N)+1):
    if P[p]==p:
        for n in range(p*p,N+1,p):
            if P[n]==n:P[n]=p
def factors(n):
    out=[]
    while n>1:
        p=P[n]
        out.append(p); n//=p
    return out
T=190
assert T<isqrt(X)
def band(p):
    return int(p**500>X**91)+int(p**500>X**103)
for h in (2,-2):
    counts=Counter()
    for n in range(X+1,2*X+1):
        m=n+h
        if P[m]!=m:continue
        f=factors(n)
        S=sorted(set(f)); k=len(f)
        assert 2 not in S and m>3
        l=sum(p.bit_length() for p in f)
        poly=[(0,1)]
        for p in S:
            poly += [(w+p.bit_length(),-s) for w,s in poly]
        F=sum(s*max(0,l-2*w)**2 for w,s in poly)
        R=1-2*(3 in S)
        assert R==(h//2)*(1 if m%3==1 else -1)
        J=band(f[0])
        for i in (0,1):
            u=(1,-2,(3*(-1)**k-1)//2)[J] if i else 1
            M=R*sum((-2 if i and band(p)==1 else 1)*4*p.bit_length()*(l-p.bit_length()) for p in S if 3<p<=T)
            lhs=u*F-M
            A=lhs if k>=3 else 0
            B=(1-3*i)*l*l if k==1 else 0
            U=F if k==2 and (f[0]==3 or f[0]>T) else 0
            assert lhs==A+B+U,(h,n,f,i,lhs,A,B,U)
        if k==1:counts['prime']+=1
        elif k==2:counts['p=3' if f[0]==3 else 'edge' if f[0]>T else 'hit']+=1
        else:
            counts['>=3,3|n' if R==-1 else '>=3,3 ndiv n']+=1
        if k==2 and f[0]==f[1]:counts['square']+=1
        if k>=3 and len(S)<k:counts['repeated']+=1
    print(h,sorted(counts.items()))
    assert len(counts)>=7
# CRT: both reduced classes mod 3p, equal weights; h=+/-2.
for p in (5,7,11,13,97):
    for h in (2,-2):
        assert sorted((1-2*(a%3==0)) for a in range(0,3*p,p) if (a+h)%3)==[-1,1]
