"""Exact audit for XP. Python 3.10+, standard library; do not use -O."""
from collections import Counter
from math import comb, factorial
from itertools import permutations,product
from random import Random
assert __debug__
rng=Random(120022)
def M(a,b,t):
 return comb(a,t)*comb(b,t)*factorial(t) if 0<=t<=min(a,b) else 0
def xp(a,b,d,q):
 if d[-1]:return 0
 F=G=H=0
 N=1
 for x,y,t,(l,u) in zip(a,b,d,q,strict=True):
  h,s=divmod(F+x+G+y-t,2)
  if s or h<H or h>min(F+x,G+y):return 0
  L=F-H;R=G-H;r=h-H
  v=min(u,x,y,r)
  if l>v:return 0
  ok=max(z+min(L,y-z)+min(R,x-z) for z in (l,v,y-L,x-R) if l<=z<=v)>=r
  f=sum(M(x,y,z)*M(L,y-z,j)*M(R,x-z,r-z-j)
        for z in range(l,v+1) for j in range(r-z+1))
  assert (f>0)==ok
  if not f:return 0
  N*=f;F+=x;G+=y;H=h
 return N
def brute(ls,rs,k,q):
 c=Counter()
 for p in permutations(range(len(rs))):
  z=[0]*k;d=[0]*k
  for l,j in zip(ls,p):
   r=rs[j]
   if l==r:z[l]+=1
   else:
    for i in range(min(l,r),max(l,r)):d[i]+=1
  if all(lo<=x<=hi for x,(lo,hi) in zip(z,q)):c[tuple(d)]+=1
 return c
def allvectors(a,b,n):
 f=g=0;opts=[]
 for x,y in zip(a,b):
  f+=x;g+=y
  opts.append(range(abs(f-g),min(f+g,2*n-f-g)+1,2))
 return product(*opts)
nb=nd=nh=0
for n in range(8):
 for k in range(1,6):
  for rep in range(12):
   ls=[rng.randrange(k) for _ in range(n)];rs=[rng.randrange(k) for _ in range(n)]
   a=[ls.count(j) for j in range(k)];b=[rs.count(j) for j in range(k)]
   q=([(0,0)]*k if rep%3==0 else [(0,n)]*k if rep%3==1 else
      [tuple(sorted((rng.randrange(min(x,y)+1),rng.randrange(min(x,y)+2)))) for x,y in zip(a,b)])
   c=brute(ls,rs,k,q);nb+=1
   if rep%3==1:assert sum(c.values())==factorial(n)
   for d in allvectors(a,b,n):
    assert xp(a,b,d,q)==c[d]
    nd+=1;nh+=int(c[d]>0)
   for _ in range(10):
    d=tuple(rng.randrange(-2,n+3) for j in range(k))
    assert xp(a,b,d,q)==c[d]
for d in ((2,0,6,0,2,0),(2,0,0,2,0)):
 k=len(d);q=[(0,0)]*k
 v=brute(list(range(k)),list(range(k)),k,q)
 assert xp([1]*k,[1]*k,d,q)==v[d]==0
 assert all(any(a[i]==d[i] for a in v) for i in range(k))
v=brute(list(range(4)),list(range(4)),4,[(0,0)]*4)
assert v[(2,0,2,0)] and v[(2,4,2,0)] and sum(v.values())==9
print('XP instances',nb,'parity-admissible paths',nd,'positive',nh,'additional tests',nb*10)
