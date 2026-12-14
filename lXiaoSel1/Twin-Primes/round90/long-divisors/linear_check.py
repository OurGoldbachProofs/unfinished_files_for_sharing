"""LD14 finite exact checks; arithmetical identities, not an analytic claim."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round89/long-divisors'))
from odd_check import sieve

def pricing():
    for z,z1,lam,beta in [("1","1.0001","1.414",".085"),
                          ("1.04","1.041","1.47",".025"),
                          ("1.06","1.0601","1.50",".0007")]:
        z,z1,l,b=map(F,(z,z1,lam,beta))
        c=z1**2/l
        assert 1<=z<z1 and z1**2<F(9,8) and F(1,2)<c<1
        # The proof chooses sqrt(2) z1 for l; the displayed rationals are
        # independent admissible nearby choices, hence upper-bound the optimum.
        e=F(3,2)-l/2-c-b
        assert e>0 and 2*z+1-5*(1-b)<0 and b<F(1,2)
        print('z,beta,margin:',z,b,float(e))

def kernel():
    # Additive units bit length; ordered prime-power lattice, each j=0,1,2.
    A=(3,5,7,11,13)
    L=43
    pmod=1000000007
    def E(t):return pow(5,t%(pmod-1),pmod)
    def div(a,b):return a*pow(b,-1,pmod)%pmod
    def mul(a,b):
        return a[0]*b[0]%pmod,(a[1]*b[0]+a[0]*b[1])%pmod
    def add(a,b):return (a[0]+b[0])%pmod,(a[1]+b[1])%pmod
    def amp(indices,u,sig):
        U=sum(p.bit_length()*j for p,j in zip(A,indices))
        M=(1-sig)*U
        a=E(u*M),M*E(u*M)
        for j,p in zip(indices,A):
            if j: a=mul(a,(1-E(-2*u*p.bit_length()),2*p.bit_length()*E(-2*u*p.bit_length())))
        return a
    cnt=0
    for t,s,sig in product((5,8,9),(6,8,10),(-1,1)):
        def price(p,j):
            if not j:return 1
            return div(3*L,4*p**j*min(L,5*p.bit_length()))
        val=(1,0)
        for p in A:
            y=p.bit_length()
            h=(1,0)
            for j in (1,2):
                v=j*(1-sig)*y
                term=((1-E(-2*t*y))*(1-E(2*s*y)),2*y*E(-2*t*y)*(1-E(2*s*y)))
                T=price(p,j)*E((t-s)*v)
                h=add(h,mul(term,(T,v*T)))
            val=mul(val,h)
        brute=(0,0)
        for idx in product(range(3),repeat=len(A)):
            B=prod(price(p,j) for p,j in zip(A,idx))
            brute=add(brute,mul(amp(idx,t,sig),(B*amp(idx,-s,sig)[0],0)))
        assert val==brute
        cnt+=1
    print("Euler values + formal first derivatives:",cnt)

def rows(X=1<<16):
    A=sieve(2*X+2)
    M=998244353
    def E(m): return pow(3,m%(M-1),M)
    rows={-2:0,2:0}
    reps=0
    for n in range(X+1,2*X,2):
        signs=[h for h in rows if not A[n+h]]
        if not signs:continue
        t=n; ps=[]; L=0
        while t>1:
            p=A[t] or t
            e=0
            while t%p==0:t//=p;L+=p.bit_length();e+=1
            ps.append((p,e))
        if len(ps)<2: continue
        sub=[(0,1)]
        for p,_ in ps:
            sub.extend([(v+p.bit_length(),-s) for v,s in sub])
        if max(e for p,e in ps)==1:
            F=sum(s*max(0,L-2*v) for v,s in sub)
            if len(ps)%2 or 2*max(p.bit_length() for p,e in ps)>=L and len(ps)>=3:
                assert F==0
            if len(ps)==4:assert F<=0
            if len(ps)==2:assert F==2*min(p.bit_length() for p,e in ps)
        else:reps+=1
        for h in signs: rows[h]+=1
        cand=[p for p,e in ps if e==1]
        if not cand:continue
        q=max(cand)
        P=prod((1-E(-2*p.bit_length())) for p,e in ps if p!=q)%M
        for a in (3,5,7):
            full=E(a*L)*sum(s*E(-2*v) for v,s in sub)
            cut=P*(E(a*L)-E((a-2)*L)*E(2*(L-q.bit_length())))
            assert (full-cut)%M==0
    assert reps
    print('shifted-prime inputs, repeated:',rows,reps)
if __name__=='__main__':
    assert __debug__
    pricing()
    kernel()
    rows()
