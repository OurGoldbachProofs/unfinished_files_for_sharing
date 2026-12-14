"""R97a. Exact fees + the two identities on one finite true-prime sample.
Replace log p inside F by a rounded positive integer, extended additively;
this replay tests identities and signs, not asymptotic estimates.
"""
from fractions import Fraction as Q
from math import log
from hashlib import sha256
from array import array

G = 4 - Q(8,100) - Q(3040092009,10**12)
K = (Q('0.371881891')+Q('0.66913022357346'),Q('1.298995947446'))
proxy = 4*(Q('.25')-Q('.206'))
assert proxy == Q('.176')
for j,k in enumerate(K):
    y = G-3*k
    assert y == (Q('.79392356427062'),Q('.019972065653'))[j]
    assert y/3 > (Q('.26464118'),Q('.00665735'))[j]
    assert (proxy*4 < y) if j==0 else (proxy/2 > y)
    print("WD"[j],"difference",y,"third",y/3,"unit quota",proxy/(1+j))

X = 2**17
L = 2*X+3
spf = array('I', range(L))
for p in range(2,L):
    if spf[p] == p and p*p<L:
        for n in range(p*p,L,p):
            if spf[n]==n:
                spf[n]=p

def row(n):
    ps=[]
    while n>1:
        p = spf[n]
        n//=p
        if n%p==0:
            return
        ps.append(p)
    k = len(ps)
    weights=[round(10**8*log(p)) for p in ps]
    total=sum(weights)
    z=[(0,1)]
    for w in weights:
        z += [(d+w,-mu) for d,mu in z]
    f=sum(mu*max(total-2*d,0)**2 for d,mu in z)
    if k>=4 and k%2==0: assert f==0
    if k==5: assert f<=0
    if k==1: assert f==total**2
    return ps[0],k,f,total**2

def evaluate(h):
    digest=sha256()
    charges=[0,0]
    counts=[0]*8
    total_true=0
    for n in range(X+1,2*X+1):
        if spf[n+h]!=n+h: continue
        w=row(n)
        if w is None: continue
        p,k,f,denom=w
        if p**100<=X: continue
        counts[k]+=1
        total_true += k==1
        lam=(-1)**k
        for j in range(2):
            if j==0:
                hi=p**500>X**91
                top=p**500>X**103
            else:
                hi=p**7>X
                top=p**7>X**2
            assert not (hi and k>=7)
            assert not top or hi
            mid=hi and not top
            u = 4 if not hi else (6*lam-2 if top else (-8 if j==0 else 5*lam-3))
            lhs=u*f
            j6=(6 if j==0 else 1)*int(mid and k==2)
            rhs=4*f-12*denom*int(k==1)-2*f*j6-12*f*int(hi and k in (3,5))
            if j==0:
                direct=(4-12*hi+6*top*(1+lam))*f
            else:
                direct=(4-7*hi+top+5*hi*lam+top*lam)*f
            assert lhs==rhs==direct
            if p**500>X**103 and p**4<=X and k==2:
                assert lhs==(4-2*j)*f and f>=0
                charges[j]+=1
            digest.update(("%d %d %d %d %d\n"%(n,j,denom,lhs,rhs)).encode())
    assert charges[0]==charges[1]>0 and total_true>0
    print(h,"squarefree counts by order",counts,"active row sample",charges[0],
          "hash",digest.hexdigest())
for h in (2,-2): evaluate(h)

