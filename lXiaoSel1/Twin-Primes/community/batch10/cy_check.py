"""Finite checks of the cylinder certificate, CRT kernels and genuine rows.
No asymptotic conclusion is drawn from a bounded experiment. Python 3.10+.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
from math import prod,isqrt
from random import Random

def certificate(fs):
    pos=[f for f in fs if min(f)>0]
    assert all(max(f)>0 for f in fs)
    A=[tuple(int(x>min(f)) for x in f) for f in pos]
    s=list(map(sum,A)); q=list(map(len,A))
    for i,j in combinations(range(len(pos)),2):
        if max(s[i]-1,0)*max(s[j]-1,0)>(q[i]-s[i])*(q[j]-s[j]):
            old=1+s[i]*s[j]
            new=s[i]+s[j]+(q[i]-s[i])*(q[j]-s[j])
            assert old>new
            for a,b in product(A[i],A[j]):
                assert 1+a*b==a+b+(1-a)*(1-b)
            return 'replace'
    y=[tuple(1 if a else Q(1-t,n-t) for a in w) for w,t,n in zip(A,s,q)]
    for f,w in zip(pos,y):
        assert sum(w)==1 and sum(a*b for a,b in zip(f,w))==sum(f)-(len(f)-1)*min(f)
    assert all(prod(c)<=1 for c in product(*[(1,*set(w)) for w in y]))
    return 'dual'
rng=Random(20261213)
tests=[[(1,2,2,2),t] for t in [(1,2,2,2),(1,2,2),(1,1,2,2),(0,2,2,2)]]
assert list(map(certificate,tests))==['replace','replace','dual','dual']
for _ in range(1500):
    fs=[]
    for i in range(rng.randint(2,6)):
        n=rng.randint(1,6)
        f=[rng.randint(0,5) for j in range(n)]
        f[-1]=rng.randint(1,5)
        fs.append(f)
    tests.append(fs)
print('CY',dict(Counter(map(certificate,tests))))

for p,q in ((5,7),(7,5),(7,11),(11,13),(13,17)):
    w=prod(r for r in (2,3,5,7,11,13,17) if r<max(p,q) and r not in (p,q))
    n0=p*((-2*pow(p,-1,q))%q)
    hs={r:{i for i in range(r) if (r<p and (n0+i*p*q)%r==0) or (r<q and (n0+2+i*p*q)%r==0)}
        for r in (2,3,5,7,11,13,17) if r<=max(p,q)}
    def ok(i):
        return all(i%r not in bad for r,bad in hs.items())
    ks=[];b=1
    for r,bad in hs.items():
        h=len(bad)
        assert h==(0 if r in (p,q) else 1 if r==2 or r>min(p,q) else 2)
        k=[Q(r*(r-len(bad | {(a-d)%r for a in bad})),(r-h)**2) for d in range(r)]
        assert sum(k)==r
        if r>=5:
            assert min(k)==Q(r*(r-2*h),(r-h)**2)
            assert sum(k)-(r-1)*min(k)==1+Q(h*h*(r-1),(r-h)**2)
        b*=sum(k)-(r-1)*min(k);ks.append(k)
    assert certificate(ks)=='dual'
    valid=[i for i in range(w) if ok(i)]
    for d in range(-5,10):
        t=sum(ok(i+d) for i in valid)
        K=prod(k[d%len(k)] for k in ks)
        assert K==Q(t*w,len(valid)**2)
    for start in (-7,0,17):
        assert abs(sum(prod(k[d%len(k)] for k in ks) for d in range(start,start+67))-67)<=b
    print('period',p,q,w,len(valid),'cost',b)

# True intervals and two independent ways of recovering the row squares.
for X in (10**4,10**5,10**6):
    B=2*X+2
    a=list(range(B+1))
    for i in range(2,isqrt(B)+1):
        if a[i]==i:
            for j in range(i*i,B+1,i):
                if a[j]==j: a[j]=i
    primes=[p for p in range(2,isqrt(X)+1) if a[p]==p and p**12>X]
    ok={(p,q) for p in primes for q in primes if p!=q and (p*q)**10<=X**7}
    A=Counter(a[X+1:2*X+1]); N=Counter(zip(a[X+1:2*X+1],a[X+3:2*X+3]))
    # Rational coefficients of the Laurent polynomial in S before dividing by H.
    total=[Q(0)]*3
    for p,q in ok:
        n0=p*((-2*pow(p,-1,q))%q)
        seq=range(n0+((X-n0)//(p*q)+1)*p*q,2*X+1,p*q)
        j=sum(1 for n in seq if a[n//p]>=p and a[(n+2)//q]>=q)
        assert j==N[p,q] and N[p,p]==0
        m=Q(A[p]*A[q],X)
        assert m>0
        total[0]+=j*j/m
        total[1]-=2*j
        total[2]+=m
    assert total[0]==sum(Q(c*c*X,A[p]*A[q]) for (p,q),c in N.items() if (p,q) in ok)
    assert total[1]==-2*sum(c for row,c in N.items() if row in ok)
    assert total[2]==sum(Q(A[p]*A[q],X) for p,q in ok)
    print('true X,rows,hits,nonempty',X,len(ok),-total[1]/2,sum(N[t]>0 for t in ok))

s=Q(27,10)
loglow=2*sum(Q(7,27)**(2*j+1)/(2*j+1) for j in range(5))
assert 4*(2*loglow-1)/(s**2*Q(568,1000)**2)>Q(10418,100000)
assert 16/s**2<Q(2195,1000) and (1+s)*Q(27,100)+Q(2,10000)==Q(9992,10000)
print('every-row rational checks passed')