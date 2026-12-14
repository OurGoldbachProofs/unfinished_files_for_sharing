"""Exact beta=0 test for slanted-order.md. Python 3 only; no downloaded code.
The dyadic transforms use P and f', with the two factors log X omitted.
"""
from math import isqrt,gcd
from fractions import Fraction as F
X=1<<21
p=257
assert X < (8*p)**2 and (4*p)**2 <= X
m=p-1
pr=bytearray(b'\x01')*(2*X+1)
pr[0:2]=b'\0\0'
for i in range(2,isqrt(2*X)+1):
    if pr[i]:
        pr[i*i::i]=bytes((2*X-i*i)//i+1)
a=[0]*p
for i in range(X+1,2*X+1):
    if pr[i]: a[i%p]+=1
b=[-2*n for n in a]
sizes=[sum(a),0,0,0]
for r in range(2,isqrt(2*X)+1):
    if not pr[r]: continue
    t=r**1000
    if t<=X**161 or X**170<t<=X**206: continue
    s=1 if t<=X**170 else 2 if t<=X**460 else 3
    for w in range(max(r,X//r)+1,2*X//r+1):
        if pr[w]:
            b[(r*w)%p] += 2 if s==3 else 1
            sizes[s]+=1
def centered(v):
    n=sum(v[1:])
    return [0]+[m*k-n for k in v[1:]]
a=centered(a)
b=centered(b) # b/(2*m) are the centered f' residue counts
assert sum(a)==sum(b)==0
assert sizes==[140336,15177,146718,28523]
assert 64**4<=p**3<128**4
def powers(d):
    h=sorted({pow(x,d,p) for x in range(1,p)})
    assert len(h)*d==m
    return h
def row(alpha,beta,d,r,h):
    Z=powers(d)
    W=powers(r)
    assert len({pow(z,-alpha,p) for z in Z})*gcd(abs(alpha),len(Z))==len(Z)
    assert sum(pow(z,beta,p)==1 for z in Z)==gcd(abs(beta),len(Z))
    raw=0
    for z in Z:
        slope=pow(z,alpha-beta,p)
        for w in W:
            off=-h*pow(z,-beta,p)*pow(w,-1,p)
            raw+=sum(a[x]*b[(slope*x+off)%p] for x in range(1,p))
    return F(raw*p,2*m*m*len(Z)*len(W))
print('X,p,counts',X,p,sizes)
for alpha,beta,d in [(1,-1,64),(2,-2,32),(2,3,64),(1,1,64)]:
    for h in [2,-2]:
        all_rel=row(alpha,beta,d,m,h)
        old_rel=row(alpha,beta,d,64,h)
        new=all_rel-old_rel
        print('alpha,beta,d,h; all, old, new:',alpha,beta,d,h,all_rel,old_rel,new)
        if (alpha,beta)==(1,-1):
            assert new!=0
            t=new
        if (alpha,beta)==(2,-2):assert new==t
        if alpha==beta==1:assert new==0

