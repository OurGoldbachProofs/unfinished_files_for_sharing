"""LD53. Finite algebra and exponents; no asymptotic call. py -3 -B wall53.py."""
from fractions import Fraction as F
from math import gcd, lcm, prod
from collections import Counter

def pf(n):
 p=2
 while p*p<=n:
  if n%p==0:
   yield p
   while n%p==0:n//=p
  p+=1
 if n>1: yield n

def phi(n):
 return n*prod(F(p-1,p) for p in pf(n))

def mu(n):
 return 0 if any(n%(p*p)==0 for p in pf(n)) else (-1)**len(tuple(pf(n)))

def alpha(n):
 return prod(F(p-1,p-2) for p in pf(n) if p>2)

def moments():
 # (3) model local factors, including prime powers
 for p in [3,5,7,11,13,17,29,149,337,499]:
  for j in range(1,5):
   d=p**j
   assert alpha(d)/(1+F(1,p*(p-2)))==F(d,phi(d))
   assert (1+F(1,p-2))*(1-F(1,p))==(1-F(1,(p-1)**2))**-1
   assert (1-F(1,p-1))/(1-F(1,p))==1-F(1,(p-1)**2)
 # (4) arbitrary integer substitute for the log coupon
 c={d:mu(d)*(72-d) for d in range(1,72,2) if mu(d)}
 A=Counter()
 for d,r in c.items():
  for e,s in c.items():
   A[lcm(d,e)]+=r*s
 for n in range(1,162,2):
  val=sum(F(v,phi(f)) for f,v in A.items() if gcd(n,f)==1)
  alt=0
  for r in c:
   if gcd(n,r)>1:continue
   s=sum(F(v,phi(d)) for d,v in c.items() if d%r==0 and gcd(n,d)==1)
   alt+=prod(p-2 for p in pf(r))*s*s
  assert val==alt
 print('model ratios, lcm coefficients, gcd checks',40,len(A),81)

def crt():
 count=0
 for h in (-2,2):
  for d in range(1,32,2):
   for e in range(1,22,2):
    q=lcm(d,e)
    hit=sum((n+h)%e==0 for n in range(d,2*q,2*d))
    v=sum(gcd(n,e)==1 for n in range(d,2*q,2*d))
    assert F(hit,q)==F(v,q*phi(e))==F(int(gcd(d,e)==1),d*e)
    count+=1
 print('CRT normalized checks',count)

def packet():
 X=1024
 w={1:1,31:-1,29:-1}
 W=lambda n:sum(v for d,v in w.items() if n%d==0)
 assert min(W(n) for n in range(X+1,2*X,2))==0 and W(31*29)==-1
 assert 31**2<X
 # tiny toy with exact periods, independent output wall identity
 E={1:7,3:-4,5:-1,7:1,9:2}
 A=Counter()
 for u,c in E.items():
  for v,s in E.items():
   A[lcm(u,v)]+=c*s
 R=lcm(*w,*E)
 model=sum(F(s*t,d*f) for d,s in w.items() for f,t in A.items() if gcd(d,f)==1)
 xi={n:sum(F(v,phi(f)) for f,v in A.items() if gcd(n,f)==1) for n in range(315)}
 resamp=sum(W(n)*xi[n%315] for n in range(1,2*R,2))/R
 assert model==resamp
 sieve={n:sum(c for e,c in E.items() if n%e==0)**2 for n in range(315)}
 # b'=11 and 13; compress by n+h=b' m. Each d and b' coprime.
 for h in (-2,2):
  for b in (11,13):
   total=sum(W(b*m-h)*sieve[m%315] for m in range(1,2*R,2))
   assert F(total,R)==model
 print('period',R,'signed model',model,'sum odd dyad',sum(W(n) for n in range(X+1,2*X,2)))

def exponents():
 assert 502+2*6<515
 assert (150+F(70,100)*1030+F(1,4)*515)==F(3999,4)
 assert F(7,8)*1030+F(1,8)*515<966
 assert 500-9*F(1,1000)>499
 print('BC sharp numerators',3999,4000)
if __name__=='__main__':
 moments()
 crt()
 packet()
 exponents()