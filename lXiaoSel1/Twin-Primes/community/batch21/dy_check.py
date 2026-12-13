"""Batch 21: integer/rational tests, not an analytic estimate."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from collections import Counter
def tri(h): return [2]*h+[0]*h
def down(h):return [0]*h+[2]*h
def area(N,seq):
 e=0;s=Q(0)
 for i,a in enumerate(seq,N+1):
  e+=a-1;s+=Q(e,i)
 assert e==0
 return s
def recover(seq):
 A=[0];G=[Q(0)]
 for i,a in enumerate(seq,1):
  A.append(A[-1]+a);G.append(G[-1]+Q(A[-1]-i,i))
 R=lambda i:G[4*i]-2*G[2*i]+G[i]
 c=0
 for k in range(2,7):
  for w in range(1<<k,len(seq)+1,1<<k):
   assert G[w]==k*G[w>>(k-1)]-(k-1)*G[w>>k]+sum((j-1)*R(w>>j) for j in range(2,k+1))
   c+=1
 for n in range(1,len(seq)//4+1):
  assert R(n)+n==sum(Q(A[2*i-1],2*i-1)+Q(A[2*i],2*i)-Q(A[i],i) for i in range(n+1,2*n+1))
 return c
def inverse_tests():
 n=sum(recover(v) for v in product(range(3),repeat=8))
 for k in range(1,10):
  n+=recover([i**2%k for i in range(96)])
 gap=0
 for N in [256,4096,16384]:
  for h in range(1,min(60,N//100)+1):
   T=area(N,tri(h))
   assert Q(h*h,2*N)<=T<=Q(h*h,N)
   V=lambda k:-area(N+2*h,down(k))
   prev=V(0)
   for k in range(2*h):
    nxt=V(k+1)
    assert 0<nxt-prev<=Q(2*k+1,N)
    if nxt>T: break
    prev=nxt
   assert prev<=T<nxt
   seq=tri(h)+down(k)
   s=T-prev;extra=0
   while s>0:
    s-=Q(1,N+len(seq)+1);extra+=1
    seq+=down(1)
   assert extra<=8*h+1 and len(seq)<100*h and -Q(1,N)<=area(N,seq)==s<=0
   gap+=1
 return n,gap
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def local():
 ct=0
 for l in [3,5,7,11,13]:
  g=Q(l,l-1);s=1-Q(1,(l-1)**2)
  def d(x,y):return g if (x==0)^(y==0) else 0 if x==0 else s
  for r in range(1,l):
   for q in range(l):
    t=[sum((p*q+2*(r+j))%l!=0 for p in range(1,l)) for j in range(2)]
    for j in range(2):
     assert t[j]*g/(l-1)==d(q,(r+j)%l)
    brute=sum(bool((p*q+2*r)%l) and bool((p2*q+2*r+2)%l) for p,p2 in product(range(1,l),repeat=2))
    assert brute==t[0]*t[1] # two independent residues, not necessarily unequal
    ct+=1
   assert sum(d(q,r)**2 for q in range(l))/l==1+Q(1,(l-1)**3)
 return ct
def test_rows(X,P,H):
 rows=Counter();flat=Counter();by_r=Counter()
 ps=[p for p in range(P+1,2*P+1) if prime(p)]
 rs=[r for r in range(H+1,2*H+1) if prime(r)]
 for r in rs:
  for q in range(X+1,2*X+1):
   if q%2==0:continue
   hits=[{p for p in ps if prime(p*q+2*r+2*i)} for i in range(2)]
   m,n=map(len,hits);inter=hits[0]&hits[1]
   pairs=sum(p!=p2 for p,p2 in product(*hits))
   assert m*n==pairs+len(inter)
   rows[m,n,len(inter)]+=1
   by_r[r]+=m*(m-1)
   flat.update(p*q+2*r for p in inter)
 rev=Counter()
 for n in range(P*X+1,4*P*X+4*H+1,2):
  if not prime(n) or not prime(n+2):continue
  for p,r in product(ps,rs):
   if (n-2*r)%p==0 and n-2*p*X<=2*r<n-p*X:rev[n]+=1
 assert flat==rev and sum(flat.values())==sum(d*ct for (i,j,d),ct in rows.items())
 assert any(d and i>1 for i,j,d in rows) and len(set(by_r.values()))>1
 return sum(rows.values()),len(flat),sum(flat.values()),max(flat.values()),len(by_r)
if __name__=='__main__':
 print('dyadic, triangles',inverse_tests(),'local',local())
 for data in [(120,12,80),(240,16,44),(600,24,112)]:
  print(data,'rows, N, D, max, prime shifts',test_rows(*data))
