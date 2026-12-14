"""R96r-D. Rational constants, exhaustive finite geometry, actual prime rows."""
from fractions import Fraction as Q
from math import prod,gcd,isqrt,comb
from itertools import product,combinations
from random import Random
from bisect import bisect_right as br, bisect_left as bl
from pathlib import Path
from hashlib import sha256
import sys,io,contextlib
assert __debug__
def primes(n):
    b=bytearray(b'\x01')*(n+1);b[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if b[p]:b[p*p::p]=b'\x00'*len(b[p*p::p])
    return b
def constants():
    path=Path(__file__).resolve().parents[2]/'round95'/'repository'
    assert sha256((path/'permutation95.py').read_bytes()).hexdigest().startswith('8084c236')
    assert sha256((path/'late95.py').read_bytes()).hexdigest().startswith('f84f9ea9')
    sys.path.insert(0,str(path))
    with contextlib.redirect_stdout(io.StringIO()):
        import permutation95 as pp
    assert pp.base>Q('.00093659')
    a=Q('.305')
    i=Q('.824')+1/a+1/(2*a*a)-4
    c=96*Q('1.782')*i
    assert c<938 and (Q('.00088431')-Q('.0008'))**2>938*Q(1,10**11)/Q('1.32')
    assert pp.base-Q('.00088431')>Q('.00005228')
    print('bound on 2C, survival floor if caps hold',c,pp.late95.show(pp.base-Q('.00088431')))
def square():
    # Short CRT with non-identical repeated roots, every squarefree d<=Z.
    ps=(2,3,5,7,11);Z=11
    for h in (-2,2):
        for qs in ((17,31),(17,31,59),(17,31,59,73)):
            sets=[{0}|{(-h*pow(q,-1,p))%p for q in (qs[:1] if p<=5 else qs)} for p in ps]
            gs=[Q(len(v),p) for v,p in zip(sets,ps)]
            subsets=[ids for i in range(len(ps)+1) for ids in combinations(range(len(ps)),i) if prod(ps[j] for j in ids)<=Z]
            def term(mask):
                return sum(prod((gs[j]-mask[j])/(1-gs[j]) for j in ids) for ids in subsets)
            H=term([0]*len(ps));mu=Q()
            for mask in product((0,1),repeat=len(ps)):
                pr=prod(x if e else 1-x for x,e in zip(gs,mask))
                mu+=pr*term(mask)**2
            assert mu==H
    print('selberg, exact short CRT: 6 cases')
def pack(y,j,k):
    # y is the strictly increasing list of actual hit positions in the group.
    i=0;ans=[]
    while i+j<=len(y):
        if y[i+j-1]-y[i]<=(j-1)*k:
            ans.append((y[i],y[i+j-1]));i+=j
        else:i+=1
    return ans
def brute(y,j,k):
    if len(y)<j:return 0
    keep=1+brute(y[j:],j,k) if y[j-1]-y[0]<=(j-1)*k else 0
    return max(keep,brute(y[1:],j,k))
def exhaustive():
    cases=0
    for n in range(1,10):
        for mask in range(1<<n):
            ys=[i for i in range(n) if mask>>i&1]
            for j in (2,3,4):
                d=j-1
                spans=[v-u for u,v in zip(ys,ys[d:])]
                assert sum(spans)<=d*(n-1)
                if spans:
                    M=max(Q(i,g**d) for i,g in enumerate(sorted(spans),1))
                    assert len(spans)**j<=j**d*M*(n-1)**d
                for k in range(1,4):
                    value=len(pack(ys,j,k))
                    assert value==brute(ys,j,k)
                    for pos in range(n):
                        y1=[u-int(u>pos) for u in ys if u!=pos]
                        assert abs(value-len(pack(y1,j,k)))<=1
                        cases+=1
    print('delete/insert geometries',cases)
def true_rows():
    X=2**20;W=15;pr=primes(2*X+2)
    # Toy W, not the asymptotic W of the proof.
    first=next(m for m in range(2,isqrt(2*X)+1) if pr[m] and m**200>X**61)
    qs=[q for q in range(isqrt(X),2*X//first+1) if pr[q]]
    rng=Random(20261214);rng.shuffle(qs)
    # distinct random priorities fixed once for all m, both signs, all j,k
    rank={q:i for i,q in enumerate(qs)}
    orders={}
    for m in range(2,isqrt(2*X)+1):
        if not pr[m] or m**200<=X**61:continue
        low=max(m,X//m)
        assert low>=isqrt(X)
        orders[m]=sorted((q for q in range(low+1,2*X//m+1) if pr[q]),key=lambda q:(q%W,rank[q]))
    assert len(orders)>0
    for h in (-2,2):
        rows=[];T=0;S0=0
        for m,L in orders.items():
            groups=[[] for _ in range(W)];hits=[]
            for i,q in enumerate(L):
                if gcd(m*q+h,W)==1:S0+=1
                if pr[m*q+h]:
                    assert gcd(m*q+h,W)==1
                    groups[q%W].append(i);hits.append(i);T+=1
            rows.append((hits,groups))
        ans=[]
        for j in (2,3,4):
            for k in (1,2,3,5,6):
                R=S=D=allspans=0
                for hits,groups in rows:
                    choice=[z for g in groups for z in pack(g,j,k)][::2]
                    assert all(v+1<x for (_,v),(x,_) in zip(choice,choice[1:]))
                    for u,v in choice:
                        cnt=br(hits,v)-bl(hits,u)
                        assert cnt==j and v-u<=(j-1)*k
                        R+=1;S+=v+1-u;D+=cnt
                    allspans+=sum(comb(br(hits,y+(j-1)*k)-i-1,j-1) for i,y in enumerate(hits))
                assert D==j*R and S-R<=(j-1)*k*R and R<=allspans
                if j==2 or k==5:ans.append((j,k,R,S,D))
        print('h,m-rows,total hits,eligible,S_0 mask; examples j,k,R,S,D',h,len(rows),T,S0,ans)
if __name__=='__main__':constants();square();exhaustive();true_rows()
