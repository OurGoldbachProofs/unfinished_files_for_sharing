"""Small exact-support check. Logs are floating diagnostics only, not bounds."""
from array import array
from collections import Counter,defaultdict
from itertools import combinations
from math import log,isqrt
from random import Random
X=1<<22
Y=5
Z=1  # floor(Y**(1/3))
V=4/15
c=V/(1-V)
L=log(X)
assert 4/V<log(X-6) and c<1
top=2*X+8
lp=array('I',range(top))
for p in range(2,isqrt(top-1)+1):
    if lp[p]==p:
        for n in range(p*p,top,p):
            if lp[n]==n:lp[n]=p
def prime(n):return lp[n]==n
def lam(n):
    s=1
    while n>1:n//=lp[n];s=-s
    return s
def rate(j,n):
    if lp[j]<=Y:return 0.
    return (1+lam(n)*(1 if lp[n]>Y else -c))/(V*log(j))
rng=Random(20261213)
table=bytearray(top)
for z in range(X//6,2*X//6+2):
    left,right=6*z-1,6*z+1
    l=rate(left,right)
    r=rate(right,left)
    assert 0<=l<=1-r<=1
    U=rng.random()
    if U<l:table[left]=1
    elif U>1-r:table[right]=1
assert all(not(table[j] and table[j+2]) for j in range(X-2,2*X+1,2))
print("X, Y, Z, stars",X,Y,Z,sum(table))
def stats(n):
    fac=[];m=n;sf=True
    while m>1:
        p=lp[m];fac.append(p);m//=p
        while m%p==0:m//=p;sf=False
    xx=[log(p)/log(n) for p in fac]
    terms=[(0.,1)]
    for x in xx:terms+=[(s+x,-sig) for s,sig in terms if s+x<.5]
    F=[sum(sig*(1-s/a)**2 for s,sig in terms if s<a) for a in (.3,.5)]
    return len(fac),sf,F
def positive(n):
    p=lp[n]
    return p*p<n and prime(n//p) and (X**.161<p<=X**.170 or p>X**.206)
for h in (-2,2):
    moments=[Counter(),Counter()];bins=defaultdict(list)
    for n in range(X+1,2*X,2):
        j=n+h
        if not(table[j] or prime(j)):continue
        k,sf,F=stats(n)
        if table[j]:
            assert not prime(n)
            if lp[n]>Y:assert lam(n)==1
            if positive(n):
                p=lp[j]
                if p!=j:
                    m=j//p
                    assert p<=lp[m] and p>Y
                    bins[(p.bit_length(),m)].append(p)
        for use,C in zip([prime(j),bool(table[j])],moments):
            if not use:continue
            C["hits"]+=1;C["B"]+=int(prime(n))
            C["F30"]+=F[0];C["F50"]+=F[1]
            if sf and 2<=k<=3:C["V"]+=F[1]
            C[k]+=F[1]
    for C in moments:
        assert abs(C["F50"]-sum(x for k,x in C.items() if type(k)==int))<1e-5
        print('h,total,B,sumF30,sumF50,V',h,C["hits"],C["B"],*[round(C[r],3) for r in ["F30","F50","V"]])
    pairs=defaultdict(list)
    for (b,m),ps in bins.items():
        for p,q in combinations(ps,2):pairs[p,q].append(m)
    C4=sum(len(ms)*(len(ms)-1)//2 for ms in pairs.values())
    assert C4
    (p,q),ms=next((key,ms) for key,ms in pairs.items() if len(ms)>1)
    a,b=ms[:2]
    j=(p*a,q*b,p*b,q*a)
    assert len(set(j))==4 and j[0]*j[1]==j[2]*j[3]
    assert all(table[r] and positive(r-h) for r in j)
    print('h,composite edges,dyadic rectangles,example',h,sum(map(len,bins.values())),C4,j)
