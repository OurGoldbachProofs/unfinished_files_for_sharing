"""R97-L33. Finite identities only. No limits, no distribution claims."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,log,gcd,lcm

def fac(n):
    k=2; f=Counter()
    while k*k<=n:
        while n%k==0:n//=k; f[k]+=1
        k+=1 if k==2 else 2
    if n>1:f[n]+=1
    return f
def divs(n):
    return [prod(x) for x in product(*[[p**i for i in range(v+1)] for p,v in fac(n).items()])]
def mu(d):
    f=fac(d)
    return 0 if sum(f.values())!=len(f) else (-1)**len(f)
def small(n,Y=7):return prod(p**i for p,i in fac(n).items() if p<=Y)
def test(n,b,d,smooth=False):
    # Actual cut slope depends on b.
    num=5+(b%3)-1
    gap=log(n)*num/10-log(d)
    sharp=int(d**10<n**num)
    if smooth: val=min(1,max(0,.5+gap/.2))
    else:val=sharp
    return (-1)**((b//3)%2)*len(divs(b))*val
def check(n, smooth):
    b=small(n); ds=divs(n)
    act=sum(mu(d)*test(n,b,d,smooth) for d in ds)
    packet=defaultdict(float); touched=Counter()
    for k in divs(b):
        for d in ds:
            if not mu(d):continue
            e=gcd(k,d); u=d//e; m=lcm(d,k)
            assert m==k*u and gcd(k,u)==1
            assert mu(d)==mu(e)*mu(u)
            v=sum(mu(k//t)*test(n,t,d,smooth) for t in divs(k))
            packet[m]+=mu(d)*v
            if e>1 and v!=0:touched['overlap']+=1
    assert abs(act-sum(packet.values()))<1e-8
    assert all(abs(v)<=len(divs(small(m)))**4+1e-8 for m,v in packet.items())
    return touched['overlap'],abs(act)>1e-7

X=2**13
prime=bytearray([1])*(2*X+3)
prime[:2]=bytes(2)
for i in range(2,int((2*X+2)**.5)+1):
    if prime[i]:
        for t in range(i*i,2*X+3,i):prime[t]=0
for h in (-2,2):
    cnt=Counter()
    for n in range(X+1,2*X+1):
        if not prime[n+h]:continue
        cnt['n']+=1
        for s in (0,1):
            k,m=check(n,s)
            cnt['overlap']+=k
            cnt['nonzero'+str(s)]+=m
        if small(n)==1:
            cnt['empty']+=1
            f=fac(n)
            if sum(f.values())==len(f) and not len(f)%2:
                assert sum(mu(d) for d in divs(n) if d*d<n)==0
    print(h,dict(cnt))

N=0
for lam in (F(0),F(1,12),F(1,4),F(3,10)):
  for B in range(4):
    for J in [5,8,10]:
        eps=(1-3*lam)/J
        p=int(6//eps)+1
        k=eps/F(2**(p*(B+3)+8))
        theta=F(1,2)-eps/8
        sigma=(1-3*lam)/2
        assert k<min(theta,(1-2*theta)/3)
        assert -sigma +1 -2*theta +2**(B+1)*k < -sigma +eps
        assert sigma-1+3*max(lam,2*k)+F(2,p)+F(2**(p*(B+3)),p)*k < -sigma+eps
        N+=1
print('two margin checks',N)

