"""LD54 elementary checks only.  py -3 -B marks54.py"""
from itertools import product
from math import prod, comb, gcd, lcm
from fractions import Fraction as F
from collections import defaultdict

P=(3,5,7,11,13,17,19,23,29,31)
W=tuple(1 if p<=5 else 2 if p<=11 else 4 for p in P) # toy masses
n=len(P); labels=list(range(1<<n)); full=(1<<n)-1
B=[sum(1<<i for i in range(n) if W[i]==z) for z in (4,2,1)]
def items(s):return [i for i in range(n) if s>>i&1]
def mass(s):return sum(W[i] for i in items(s))
def prob(s):return prod((1 if s>>i&1 else p-2) for i,p in enumerate(P))
def low(z):return sum(1<<i for i in range(n) if W[i]<=z)
def allmiss(s,m):
 u=[]; tails=[]
 for i,b in enumerate(B):
  k=(s&b).bit_count(); r=2*(m+i)
  u.append(sum((-1)**v*comb(k,v) for v in range(r+1)))
  tails.append(comb(k,r+1))
 return prod(u),sum(v*prod(u[:i]+u[i+1:]) for i,v in enumerate(tails))

def masks():
 pos=tiny=0
 for m in (1,2,3):
  a=[]; b=[]
  for s in labels:
   u,v=allmiss(s,m)
   assert 0<=u-(s==0)<=v
   pos+=u>(s==0)
   a.append(u); b.append(v)
  for h in (a,b):
   for i in range(n):
    for s in labels:
     if s>>i&1:h[s]-=h[s^(1<<i)]
   assert max(map(abs,h))<=1
   assert all(mass(s)<=4*(4*m+6) for s in labels if h[s])
   tiny+=sum(v!=0 for v in h)
 # all signs of a non-monotone payoff, compressed as a joint variation count
 diffs=fail=0
 for s in labels:
  r=s
  while True:
   u0=None
   for m in (1,2,3):
    u,v=allmiss(s^r,m)
    if u0 is not None:assert abs(u-u0)<=v+v0
    u0,v0=u,v
    diffs+=1
   assert u0==int(s==r)
   if r==0:break
   r=(r-1)&s
 print('masks nontrivial, support, contained-pair steps',pos,tiny,diffs)

def seasons():
 # On ten actual primes the unconditioned law is exact over this finite cube.
 den=prod(p-1 for p in P)
 assert sum(prob(s) for s in labels)==den
 odds=[F(1,p-2) for p in P]
 layer=[F(sum(prob(s) for s in labels if s.bit_count()==l),den) for l in range(n+1)]
 for l in range(n+1):
  assert layer[l]==prod(1-F(1,p-1) for p in P)*sum(prod(odds[i] for i in items(s)) for s in labels if s.bit_count()==l)
  for i,p in enumerate(P):
   assert sum(prob(s) for s in labels if (s>>i)&1 and s.bit_count()==l)<=odds[i]*layer[l-1]*den if l else True
 for z in (1,2,4):
  hi=full^low(z); lo=low(z)
  f=prod(1+odds[i] for i in items(hi))
  tilt={i:1+F(W[i],z) for i in items(lo)}
  for j in range(n+1):
   C=max([F(1)]+[layer[t-1]/layer[t] for t in range(1,j+1)])
   for v in range(j+1):
    x=sum(prob(s)*prod(tilt[i] for i in items(lo&s)) for s in labels if (lo&s).bit_count()==j-v)
    assert x<=den*layer[j]*C**v*f*prod(1+C*odds[i]*(tilt[i]-1) for i in tilt)
 print('model denominator, layers, tilted comparisons',den,len(layer),3*comb(n+2,2))

def crossings():
 cases=[0,0]
 for xi in range(1,32):
  for s in labels:
   if mass(s)<=xi: continue
   for z in (2,1,F(1,2)):
    l=s&low(z)
    if mass(l)<=xi: break
   assert mass(l)<=xi<mass(s&low(2*z))
   # each finite support list has total mass <=32; the toy ceiling here is 32/z
   assert s.bit_count()-l.bit_count()<=32/z
   if mass(l)>F(xi,2): cases[0]+=1
   else:
    k=-(-xi//(4*z))
    assert (s&(low(2*z)^low(z))).bit_count()>=k
    assert k*2*z<=F(xi,2)+2*z
    cases[1]+=1
 print('low large, high witness',cases)
 # only the arithmetic powers used in the manuscript
 for m in range(1,101):
  assert sum((2*(m+i)+1)*2**(100-i) for i in range(101))<(4*m+6)*2**100
  assert (m+4*m+8)<=6*m if m>=10 else True
 for j in range(1,41):
  c=F(1,10**7*(j+10)); delta=(5*(j+10)+8)*c*100
  assert 9*delta/100<delta< F(1,1000)
  assert F(61,100)+11*delta/100<F(137,224)
  assert F(127,100)+11*delta/100<F(41,32)

def rows():
 # Disjoint dyad-only signed and lcm packets; do not use positivity elsewhere.
 w={1:1,29:-1,31:-1}
 p=(3,5,7,11,13)
 def prime(a):return a>1 and all(a%b for b in range(2,int(a**.5)+1))
 assert all(gcd(d,q)==1 for d in w for q in p)
 hit=[]
 for h in (-2,2):
  x=1024; counts=defaultdict(int)
  for a in range(x+1,2*x,2):
   u=sum(v for d,v in w.items() if a%d==0)
   assert u>=0
   if u and prime(a+h): counts[tuple(q for q in p if a%q==0)]+=u
  bylayer=[sum(v for s,v in counts.items() if len(s)==k) for k in range(6)]
  assert sum(bylayer)==sum(counts.values())
  hit.append(bylayer)
 print('finite minus plus rows by count',hit)
if __name__=='__main__':
 masks();seasons();crossings();rows()