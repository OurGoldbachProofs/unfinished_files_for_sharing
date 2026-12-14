"""R87: exact finite reconstruction. No imported theorem or asymptotic rate is tested."""
from fractions import Fraction as F
from math import isqrt
from array import array

X=1<<21
D=7*isqrt(X)//8
K=15
Z=2*X//D   # p>Z iff p>2X/D
LIM=2*X+3
P=bytearray([1])*LIM
P[:2]=b'\0\0'
for p in range(2,isqrt(LIM-1)+1):
    if P[p]:
        P[p*p::p]=bytes((LIM-1-p*p)//p+1)
rough=bytearray([1])*(D+1)
mu=[1]*(D+1)
phi=list(range(D+1))
omega=[0]*(D+1)
for p in range(2,D+1):
    if not P[p]: continue
    for r in range(p,D+1,p):
        phi[r]=phi[r]//p*(p-1)
        mu[r]=-mu[r]
        if p**1000<=X**161: rough[r]=0
    for r in range(p*p,D+1,p*p):mu[r]=0
    t=p
    while t<=D:
        for r in range(t,D+1,t):omega[r]+=1
        t*=p
A=[a for a in range(1,D+1) if rough[a]]
assert max(omega[a] for a in A)<=3
mall=lambda y:sum((F(mu[t],phi[t]) for t in range(1,y+1,2)),F())
assert mall(11)==-F(1,60) and mall(12)==mall(11)
non=bytearray(LIM)
for q in range(Z+1,LIM):
    if P[q]:
        for n in range((X//q+1)*q,2*X+1,q):
            assert not non[n]
            non[n]=1
print("X D Z_floor,#A",X,D,Z,len(A))
for h in [2,-2]:
    T=array('i',[0])*(D+1)
    S=array('i',[0])*(D+1)
    for d in range(1,D+1,2):
        if d*(X//d+1)%2: n0=d*(X//d+1)
        else:n0=d*(X//d+2)
        for n in range(n0,2*X+1,2*d):
            if P[n+h]:
                T[d]+=1
                if not non[n]: S[d]+=1
    rows={}
    for a in A:
        smooth=sum(mu[t]*S[a*t] for t in range(1,D//a+1,2))
        all_=sum(mu[t]*T[a*t] for t in range(1,D//a+1,2))
        uq=sum(P[q]*P[a*q+h] for q in range(max(X//a,Z)+1,2*X//a+1))
        assert all_==smooth+uq
        rows[a]=(all_,smooth,uq)
    print("h",h," B-sheet",rows[1])
    for tag,lab in [('interior',[a for a in A if a*K<=D]),
                    ('edge',[a for a in A if a*K>D]),
                    ('edge-P',[a for a in A if a*K>D and P[a]]),
                    ('edge-P2',[a for a in A if a*K>D and omega[a]==2]),
                    ('profile(11,13)',[a for a in A if P[a] and 11*a<=D<13*a])]:
        tt,ss,uu=[sum(rows[a][j] for a in lab) for j in range(3)]
        print(tag,len(lab),"T,S,U:",tt,ss,uu,"S+,S-:",
              sum(max(0,rows[a][1]) for a in lab),sum(min(0,rows[a][1]) for a in lab))
        if tag.startswith('profile'):print([(a,rows[a]) for a in lab])
    assert rows[1][2]==sum(P[n]*P[n+h] for n in range(X+1,2*X+1))
