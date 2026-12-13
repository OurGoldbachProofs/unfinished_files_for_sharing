"""Offline finite tests for MT/HG. No primality heuristics; toys ignore asymptotic bins."""
from itertools import permutations, product, combinations, combinations_with_replacement
from math import factorial,comb,prod,isqrt
from collections import Counter,defaultdict
from fractions import Fraction as Q

def threshold(word):
 n=len(word);r=n//2
 return min(word[i+r]-word[i] for i in range(n-r))
def ways(word):
 return factorial(len(word))//prod(factorial(v) for v in Counter(word).values())
def matrix(k,J,a):
 if k%2:return 0
 r=k//2
 state={(0,0):1}
 for _ in range(J-a):
  new=Counter()
  for (x,y),v in state.items():
   for i in range(r-x+1):
    for j in range(min(r-y,x+i-y)+1):
     new[x+i,y+j]+=v*comb(k-x-y,i)*comb(k-x-y-i,j)
  state=new
 return state.get((r,r),0)
mcount,orbits,forms=0,0,0
for k in range(1,9):
 for J in range(1,9):
  counts=Counter()
  for w in combinations_with_replacement(range(J),k):
   opt=threshold(w)
   if k<=6 and J<=6:
    direct=max(min(abs(x-y) for x,y in zip(w,v)) for v in permutations(w))
    assert direct==opt
    orbits+=1
   for a in range(opt+1):
    counts[a]+=ways(w)
   mcount+=1
  assert counts[0]==J**k
  for a in range((J+1)//2,J+1):
   assert counts[a]==matrix(k,J,a)
   forms+=1
print('multisets, direct optimum, two-block counts',mcount,orbits,forms)
# Even with ties and forced movement there is an injection on the whole class.
graphs=0
for k in range(2,6):
 for w in combinations_with_replacement(range(5),k):
  a=threshold(w)
  if not a:continue
  vertices=set(permutations(w))
  E={x:[y for y in vertices if min(abs(u-v) for u,v in zip(x,y))>=a] for x in vertices}
  assert len(set(map(len,E.values())))==1 and E[w]
  match={}
  def visit(x,used):
   for y in E[x]:
    if y in used:continue
    used.add(y)
    if y not in match or visit(match[y],used):
     match[y]=x
     return True
   return False
  assert all(visit(x,set()) for x in vertices)
  assert len(match)==len(vertices)
  graphs+=1
print('orbit matchings',graphs)
# Ceiling rather than floor in the prime transport, tested at all endpoints.
moves=0
for J in range(2,32):
 for i in range(40):
  g=(i*J+39)//40+1
  if g>=J:continue
  assert Q(g-1,J)>=Q(i,40)
  moves+=1
assert (1+int(10*.15)-1)/10<.15
print('bin moves',moves)
paths=0
for k in range(1,15):
 r=k//2
 for n in range(r,k+1):
  ok=0
  for s in product((-1,1),repeat=n):
   x=s.count(-1)
   if x>r:continue
   for step in s:
    x+=step
    if x>r:break
   else:ok+=1
  assert ok==sum(comb(n,i)-comb(n,r+1) for i in range(n-r,r+1))
  paths+=1
print('partial scan paths, critical probabilities',paths,[Q(comb(2*r,r),4**r*(r+1)) for r in range(1,7)])
# Hidden perfect matching and the variance averaged over the matching.
def matchings(S):
 if not S:
  yield ();return
 i=min(S)
 for j in sorted(S-{i}):
  for rest in matchings(S-{i,j}):yield ((i,j),)+rest
m=6;M=4
pairs=list(combinations(range(m),2))
bad=Counter();cov=Counter();nmatch=0
for matching in matchings(set(range(m))):
 nmatch+=1
 v={i:r for r,p in enumerate(matching) for i in p}
 lines={p:defaultdict(lambda:[0,0]) for p in pairs}
 for word in product(range(M),repeat=m):
  s=par=0
  for i,x in enumerate(word):
   s^=x;par^=(x&v[i]).bit_count()%2
  if s:continue
  for p in pairs:
   key=tuple(x for i,x in enumerate(word) if i not in p)
   lines[p][key][par]+=1
 for p in pairs:
  x=list(lines[p].values())
  assert len(x)==M**(m-2)
  shared=p in matching
  if shared:assert all(sorted(a)==[0,M] for a in x)
  else:assert all(a==[M//2,M//2] for a in x)
  assert sum(a[0] for a in x)==M**(m-1)//2
  # 2M times the colored proportion is normalized around one.
  cov[p]+=Q(sum((2*a[0]-M)**2 for a in x),len(x)*M*M)
  bad[p]+=int(shared)
assert set(v/nmatch for v in cov.values())=={Q(1,m-1)}
assert set(bad.values())=={nmatch//(m-1)}
print('matchings, pairs tested, normalized pair variance',nmatch,nmatch*len(pairs),cov[(0,1)]/nmatch)
# Genuine integer-position toy: each factor has three choices, not a limit experiment.
b,h=5,7
T=((11,13,17),(19,23,29),(31,37,41),(43,47,53),(59,61,67),(71,73,79))
N=isqrt(6*b*h*prod(map(max,T))+1)
sieve=bytearray([1])*(N+1)
for j in range(2,isqrt(N)+1):
 if sieve[j]:sieve[j*j::j]=bytes((N-j*j)//j+1)
pr=[j for j in range(2,N+1) if sieve[j]]
def prime(n):
 for p in pr:
  if p*p>n:return True
  if not n%p:return False
 return True
rows={tuple(t):tuple(prime(6*b*h*prod(t)+z) for z in (-1,1)) for t in product(*T)}
hist=Counter();witness={}
for t in rows:
 E=set()
 for i,j in pairs:
  counts=[0,0]
  for u,v in product(T[i],T[j]):
   if u==t[i] or v==t[j]:continue
   w=list(t);w[i]=u;w[j]=v
   a,c=rows[tuple(w)];counts[0]+=a;counts[1]+=c
  if min(counts):E.add((i,j))
 clique=max((S for n in range(1,m+1) for S in combinations(range(m),n) if all(p in E for p in combinations(S,2))),key=len)
 hist[len(clique)]+=1;witness.setdefault(len(clique),(t,clique))
print('genuine positions, clique sizes, max toy',len(rows),dict(hist),witness[max(hist)])