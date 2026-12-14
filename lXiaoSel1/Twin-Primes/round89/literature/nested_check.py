"""Arithmetic source/sink test for the nested rough outputs. No foreign code."""
from array import array
from fractions import Fraction as F
from math import prod, isqrt, log
X=1<<20
Y=5
T=Y**4
N=2*X+4
pmin=array('I',range(N))
for p in range(2,isqrt(N-1)+1):
    if pmin[p]==p:
        for t in range(p*p,N,p):
            if pmin[t]==t:pmin[t]=p
def P(n):return n>1 and pmin[n]==n
def V(y):return prod(F(p-1,p) for p in range(2,y+1) if P(p))
V0,V1=V(Y),V(T)
def coeff(p):
    return int(X**.161<p<=X**.170)+int(X**.206<p<=X**.46)+2*int(p>X**.46)
print("Y,T,V(T)/V(Y)",Y,T,float(V1/V0))
m=-1+sum(0.5*log(b*(1-a)/(a*(1-b))) for (a,b) in [(.161,.17),(.206,.46)])+log(.54/.46)
print("m, asymptotic source cost, inner shrink, disjoint loss and refill",m,2*(1+m),.5*(1+m),1.5*(1+m))
for h in (-2,2):
    all_rows=surv=real=loss=0
    for n in range(X+1,2*X+1,2):
        p=pmin[n]
        if p<=Y or p==n or n//p==p or not P(n//p):continue
        val=coeff(p)
        if not val:continue
        d=pmin[n+h]
        real+=val*int(P(n+h))
        if d<=Y:continue
        all_rows+=val
        if d>T:surv+=val
        else:
            assert P(d) and d<n+h and not P(n+h)
            loss+=val
    assert loss+surv==all_rows and real<=surv
    # Measure in common exact units before the log normalization.
    src=all_rows/V0
    sink=surv/V1
    debit=loss/V0
    refund=surv*(1/V1-1/V0)
    assert src-debit+refund==sink
    print('h',h,'twice w: before, after, genuine, lost',all_rows,surv,real,loss,
          'finite ratio',round(surv/all_rows,7))
    print('label counts (a,all q,old,new,true)')
    for a in [1,3,9,15,27,35]:
        r=[pmin[a*q+h] for q in range(X//a+1,2*X//a+1) if P(q)]
        genuine=sum(P(a*q+h) and P(q) for q in range(X//a+1,2*X//a+1))
        print(a,len(r),sum(d>Y for d in r),sum(d>T for d in r),genuine)
print('passed; finite raw counts, not an asymptotic or a small-X Bernoulli score')
