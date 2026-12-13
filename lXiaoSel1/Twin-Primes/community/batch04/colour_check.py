"""Exact checks of local ratio fibres and of the parity encoding.
Small sharp-window samples are diagnostics only, not smooth asymptotic evidence."""
import json
from math import gcd
from collections import Counter
from array import array
assert __debug__
def factors(m):
    a=2; out=[]
    while a*a<=m:
        if m%a==0:
            q=1
            while m%a==0:
                m//=a;q*=a
            out.append((a,q))
        a+=1
    if m>1:out.append((m,m))
    return out
def ch(m):
    pairs=[x for x in range(m) if gcd(x*(x+2),m)==1]
    assert m-1 in pairs
    D=Counter((1+2*pow(x,-1,m))%m for x in pairs)
    f=factors(m)
    def expected(y):
        if gcd(y,m)>1:return 0
        mul=1
        for p,q in f:
            if p==2:
                if q>=4:
                    if y%4!=3:return 0
                    mul*=2
            elif y%p==1:return 0
        return mul
    assert all(D[y]==expected(y) for y in range(m))
    if m%3==0:assert all((x%3,(x+2)%3)==(2,1) for x in pairs)
    if m%4==0:assert {(x%4,(x+2)%4) for x in pairs}=={(1,3),(3,1)}
    if m==5:
        assert sum(n*(1 if y in (1,4) else -1) for y,n in D.items())==-1 and len(pairs)==3
    return len(pairs)
def windows():
    B=2**20; N=2*B+3
    p=array('I',range(N))
    for i in range(2,1500):
        if p[i]==i:
            for j in range(i*i,N,i):
                if p[j]==j:p[j]=i
    parity=bytearray(N); colour=bytearray(N)
    for j in range(2,N):
        parity[j]=parity[j//p[j]]^1
        colour[j]=colour[j//p[j]]^(p[j]%3==1)
    data=[]
    for L in [10,13,16,19,20]:
        X=2**L
        c=1
        while (c+1)**200<=X**53:c+=1
        # exact X^.265 cutoff, and all its candidates are tested with multiplicity
        E=Counter()
        for i in range(X+1,2*X+1):
            if min(p[i],p[i+2])<=c:continue
            assert i%3==2 and (i+2)%3==1
            assert parity[i]==1-colour[i] and parity[i+2]==colour[i+2]
            E[parity[i],parity[i+2]]+=1
        d=sum(E.values()); assert d>0
        a=E[1,1]+E[0,0];b=2*E[1,1]+E[0,1]+E[1,0]
        assert 2*E[1,1]==a+b-d
        data.append(dict(X=X,cut_floor=c,edges=d,equal=a,odd_ends=b,
                         both_odd=E[1,1],equal_half_or_more=(2*a>=d),odd_half_or_more=(b>=d)))
    return data
print(json.dumps(dict(local_moduli=419,unit_pairs=sum(ch(i) for i in range(2,421)),
                      diagnostic_sharp_windows=windows()),indent=2))
