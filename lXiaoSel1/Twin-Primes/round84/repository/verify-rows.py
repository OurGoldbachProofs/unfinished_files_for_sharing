"""Independent beta=0 replay. No imports from the original numerical program.
Run with py -3 -B verify-rows.py; Python stdlib only.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path
import csv, hashlib
assert __debug__
X=2**21
# Sieve least factors in descending order, so last write is the least factor.
from array import array
r=isqrt(2*X)
small=[n for n in range(2,r+1) if all(n%j for j in range(2,isqrt(n)+1))]
spf=array('H',[0])*(2*X+1)
for p in reversed(small):
    spf[p*p::p]=array('H',[p])*(2*X//p-p+1)
W={k:[] for k in ['P','low','mid','bal']}
def band(p):
    u=p**1000
    if X**161<u<=X**170:return 'low'
    if X**206<u<=X**460:return 'mid'
    if X**460<u:return 'bal'
idx={p:band(p) for p in small}
for n in range(X+1,2*X+1):
    p=spf[n]
    if not p:W['P'].append(n)
    elif spf[n//p]==0 and n!=p*p and idx[p] is not None:W[idx[p]].append(n)
print({k:len(v) for k,v in W.items()})
P=[p for p in small if (8*p)**2>X>=(4*p)**2]
fp=Path(__file__).resolve().parents[1]/'lead'/'prime_rows.csv'
def mob(d):
    if d==1:return 1
    t=next(x for x in small if d%x==0)
    return 0 if d%(t*t)==0 else -mob(d//t)
def ram(d,l):
    return sum(z*mob(d//z) for z in range(1,gcd(d,l)+1) if d%z==0 and l%z==0)
with fp.open('r',encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
view={(int(v['p']),v['list']):v for v in rows}
assert len(view)==len(rows)==5*len(P)==150
fields='total diag even odd low high evenhi'.split()
cnt=0
for p in P:
    m=p-1
    ds=[i for i in range(1,p) if m%i==0]
    g=next(g for g in range(2,p) if all(pow(g,d,p)!=1 for d in ds[:-1]))
    K={d:[ram(d,l) for l in range(m)] for d in ds}
    def centered(v):
        b=Counter(n%p for n in v)
        s=len(v)-b[0]
        return [0]+[m*b[j]-s for j in range(1,p)]
    A={k:centered(v) for k,v in W.items()}
    A['fprime']=[-2*a+b+c+2*d for a,b,c,d in zip(A['P'],A['low'],A['mid'],A['bal'])]
    for k,v in A.items():
        # For each twist 2*g^l use the integer correlation. Project directly
        # by Ramanujan sums on the cyclic exponent group Z/(p-1).
        y=A['P']*2
        T=[]
        for l in range(m):
            u=2*pow(g,l,p)%p
            T.append(p*sum(y[u+i]*z for i,z in enumerate(v)))
        sc=2 if k=='fprime' else 1
        R={d:F(sum(b*z for b,z in zip(K[d],T)),m**3*sc) for d in ds}
        ev=lambda d:m%(2*d)==0
        cuts=[lambda d:True,lambda d:d==1,lambda d:d!=1 and ev(d),lambda d:not ev(d),
              lambda d:d!=1 and d**4<=p**3,lambda d:d**4>p**3,lambda d:d**4>p**3 and ev(d)]
        for h,f in zip(fields,cuts):
            val=sum(R[d] for d in ds if f(d))
            assert val==F(view[p,k][h]),(p,k,h,val,view[p,k][h])
            cnt+=1
print('CSV SHA256:',hashlib.sha256(fp.read_bytes()).hexdigest())
print('PASS:',len(P),'primes',len(view),'rows',cnt,'rational comparisons. beta=0 only.')

