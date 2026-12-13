# C　关于系数与换序的有限恒等式检查

[平权稿](C-complete.zh.md) 与 [先除后展开稿](C-complete-divide.zh.md) 的数值检查只用 Python 标准库。逐个比较有理数，导数按每个 \(\log p\) 的系数拆开。令 \(m=N-p\)，三元检验的 \(q\) 是 \(m\) 的每个真素因子，\(X\) 取 2、4、17。右端 \(\log(m/a)\) 中 \(\log q\) 的系数是 \(v_q(m)-1_{q\mid a}\)，因为 \(a\) 平方自由。

在 4 至 300 的全部偶数、半径 5、14、21 上，实际得到 Q 检查 447 次、逐素数导数 1741 次、\((m,q,X)\) 检查 63999 次，其中 17620 次满足 \(R\ge q>X\)。全通过。有限检验不涉及 BV 或渐近式，不构成母题数值证明。

```python
from fractions import Fraction as Fr
from math import gcd,lcm,prod
def fac(n):
 return [p for p in primes if n%p==0]
def sf(n):
 return all(n%(p*p) for p in fac(n))
def mu(n):
 return (-1)**len(fac(n))
def phi(n):
 return prod(p-1 for p in fac(n))*n//prod(fac(n))
def H(n):
 return Fr(1,prod(p-2 for p in fac(n)))
def div(m):
 return [d for d in range(1,m+1) if m%d==0]
primes=[p for p in range(2,301) if not any(p%a==0 for a in range(2,p))]
C1=C2=C3=C4=0
for N in range(4,301,2):
 for R in (5,14,21):
  U=[d for d in range(1,R+1) if sf(d) and gcd(N,d)==1]
  G=sum(H(d) for d in U)
  lam={d:mu(d)*phi(d)*H(d)*sum(H(b) for b in U if b*d<=R and gcd(b,d)==1)/G for d in U}
  B={}
  for d in U:
   for e in U:
    l=lcm(d,e)
    B[l]=B.get(l,0)+lam[d]*lam[e]
  assert sum(b/phi(l) for l,b in B.items())==1/G
  C1+=1
  for p in U:
   if p in primes:
    assert -sum(b/phi(l) for l,b in B.items() if l%p==0)*(1-Fr(1,(p-1)**2))==sum(H(d)*Fr(p,p-1) for d in U if d%p==0)/(G*G)
    C2+=1
  for m in range(1,N):
   if N-m not in primes or gcd(m,N)>1:continue
   for q in fac(m):
    e=0
    while m%(q**(e+1))==0:e+=1
    for X in (2,4,17):
     j=0
     while q**(j+1)<=X:j+=1
     lhs=sum(sum(lam[d] for d in U if (m//(q**i))%d==0)**2 for i in range(j+1,e+1))
     rhs=sum(b*max(e-int(a%q==0)-j,0) for a,b in B.items() if m%a==0)
     assert lhs==rhs
     C3+=1
     C4+=int(R>X and q<=R and q>X)
print('Q checks',C1,'derivatives',C2,'m,q,X checks',C3,'including R>=q>X',C4)
```
