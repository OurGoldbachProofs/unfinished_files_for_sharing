"""Local examples and exact identities, not a proof of uniform asymptotics."""
from math import isqrt,prod
from itertools import product,permutations
from collections import Counter
from fractions import Fraction as Q

def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def lp():
 # h=2; derive the vectors (x,y), then enumerate probabilities directly.
 def pairs(v0,v1):
  z=list(zip(v0,v1))
  assert all(a>b>a/2 for a,b in z)
  return [(2*b-a,2*(a-b)) for a,b in z]
 def atoms(ps):
  ret=Counter()
  for word in product(range(3),repeat=len(ps)):
   u=2**word.count(0);v=2**(len(ps)-word.count(2))
   ret[u,v]+=prod(Q((1,x,y)[c],1+x+y) for (x,y),c in zip(ps,word))
  assert sum(ret.values())==1
  return ret
 def slice(ps,l):
  z=Counter()
  for (u,v),w in atoms(ps).items():z[u]+=w*v**l
  return z
 def table(ps,l):
  return [sum(w*u**k for u,w in slice(ps,l).items()) for k in range(2**(len(ps)+1))]
 for m in range(1,4):
  v0=[5+Q(i,10) for i in range(m)]
  if m==1:v1=[[Q(4)],[Q(9,2)]]
  elif m==2:v1=list(permutations([Q(4),Q(41,10)]))
  else:v1=[[4+Q(i,30) for i in pi] for pi in [(1,0,2),(0,2,1)]]
  a,b=[pairs(v0,w) for w in v1]
  assert sorted(a)!=sorted(b)
  for l in range(m):
   assert slice(a,l)==slice(b,l) and table(a,l)==table(b,l)
  assert slice(a,m)!=slice(b,m) and table(a,m)!=table(b,m)
  print('LP missing',m,'first distinct',next(i for i,(u,v) in enumerate(zip(table(a,m),table(b,m))) if u!=v))
 assert Q(6,5)*Q(10,9)==Q(4,3)
def local():
 ct=0;lifts=0
 for l in [3,5,7,11,13,17]:
  h=l-1;g=Q(l,h);s=1-Q(1,h*h)
  for n,p0 in product(range(1,l),repeat=2):
   if (n+2)%l==0:continue
   words=Counter()
   for r in range(1,l):
    q=((n-2*r)*pow(p0,-1,l))%l
    words[tuple(g*sum((p*q+2*(r+i))%l!=0 for p in range(1,l))/h for i in (0,1))]+=1
   assert words==Counter({(g,g):1,(s,g):1,(s,s):l-3})
   m0,m1=[sum(v[i]*c for v,c in words.items())/h for i in (0,1)]
   assert m0==1+Q(1,h**3) and m1==1+Q(1,h*h)+Q(2,h**3)
   ct+=1
  for n in range(1,l):
   R=n*pow(2,-1,l)%l
   assert {(n-2*(R+j*l))//l%l for j in range(l)}==set(range(l))
   lifts+=1
 return ct,lifts
def forms():
 ct=0
 for p0,p,p2 in permutations((5,7,11,13,17,19),3):
  for n in (431,841,881):
   if n%p0==0:continue
   r0=n*pow(2,-1,p0)%p0
   q0=(n-2*r0)//p0
   for i,i2 in product(range(2),repeat=2):
    a=n+(p-p0)*q0+2*i;b=-2*(p-p0)
    c=n+(p2-p0)*q0+2*i2;d=-2*(p2-p0)
    assert p0*a-b*r0==n*p+2*i*p0
    delta=(n+2*i2)*p-(n+2*i)*p2+2*(i-i2)*p0
    assert a*d-b*c==2*delta!=0
    ct+=1
 return ct
def anchors(X,P):
 ps=[p for p in range(P+1,2*P+1) if prime(p)]
 rs=[p for p in range(X+1,2*X+1) if prime(p)]
 W=prod(p for p in range(2,2*P+1) if prime(p))
 from math import gcd
 c=Counter(); nn=set();twins=set()
 for p0 in ps:
  for n in range((p0+4)*X+1,(2*p0+2)*X+1):
   if gcd(n*(n+2),W)!=1:continue
   nn.add(n)
   if prime(n) and prime(n+2):twins.add(n)
   vals=[r for r in rs if (n-2*r)%p0==0]
   for r in vals:
    q=(n-2*r)//p0
    assert q%2 and X<q<=2*X
    z=[{p for p in ps if p!=p0 and prime(p*q+2*r+2*i)} for i in range(2)]
    c[len(z[0]),len(z[1]),len(z[0]&z[1])]+=1
 assert twins and nn-twins and any(d for i,j,d in c)
 return len(nn),len(twins),sum(c.values()),sum(d*count for (i,j,d),count in c.items())
if __name__=='__main__':
 lp();print('CRT, lifts',local(),'determinants',forms())
 for a,b in [(300,12),(600,16),(1000,18)]:print(a,b,anchors(a,b))
