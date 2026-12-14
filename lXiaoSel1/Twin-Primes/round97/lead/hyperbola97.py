"""Checks local models and finite identities of hyperbola.md, not any asymptotic."""
from fractions import Fraction as F
from math import comb, isqrt, prod
from itertools import product
from hashlib import sha256
from collections import Counter

def words():
    # Verify full records at repeated powers, using a terminal tail atom.
    P=(3,5,7,11)
    powers=0
    for p in P:
        q=F(1,p-1)
        def tail(a):
            return F(1) if not a else q/p**(a-1)
        for a in range(9):
            f=tail(a)
            assert tail(a+1)/f == (F(1,p) if a else q)
            assert (tail(a)-tail(a+1))/f == 1-(F(1,p) if a else q)
            powers+=1
        # Tail-sum identities for the full local moments (series summed exactly).
        assert (1+q)*(1-F(1,p))==1
        assert (1+q/(1-F(2,p)))*(1-F(1,p))==1+F(2,p*(p-2))
        assert (1+q/(1-F(1,p)))*(1-F(1,p))==1+F(1,p*(p-1))
    tot=F(); atoms=0
    for exps in product(range(6), repeat=4):
        h=F(1)
        for p,a in zip(P,exps):
            h*=(F(p-2,p-1) if a==0 else
                F(1,p**a) if a<5 else F(1,p**4*(p-1)))
        tot+=h; atoms+=1
    assert tot==1
    # exact upper polynomials and first excess, on two separate axes.
    count=0
    def packet(ns):
        U=[]; E=[]
        for i,N in enumerate(ns):
            k=2*(1+i)
            U.append(sum((-1)**j*comb(N,j) for j in range(k+1)))
            E.append(comb(N,k+1))
        return prod(U),sum(x*prod(U[:i])*prod(U[i+1:]) for i,x in enumerate(E))
    for ns in product(range(10), repeat=3):
        u,e=packet(ns)
        assert 0<=u-int(not sum(ns))<=e
        count+=1
    cross=0
    for b in [1,3,9,5,15,35,77,231]:
        size=prod(P)
        for h in [-2,2]:
            for I,O in [(P[:2],P[1:]),(P,P),((),P),(P[:3],P)]:
                good=0
                for t in range(size):
                    a=sum(t%p==0 for p in I)
                    o=sum((b*t+h)%p==0 for p in O)
                    assert packet([a])[0]*packet([o])[0]>=int(a==o==0)
                    good+=not (a or o)
                assert good==prod(p-int(p in I)-int(p in O and b%p!=0) for p in P)
                cross+=size
    print("prime powers / product atoms / Bonferroni / joint CRT",powers,atoms,count,cross)

def assignments():
    # grid scaled by 10^6; c below .001/32 for the analytic use.
    chk=0
    for b,v in product([0,1,17,35000,41666,41667],[0,1,11,150,1000,2000]):
        for r in [0,1,13,130,517,1317,20000,471231]:
            for c in [1,2,4,8,16,24,31]:
                a=min(F(r)+F(v,2),1000)
                if a<32*c: continue
                m=a//(16*c)
                z=(4*m+6)*c
                x=b+v
                w=F(1000000-b,2)-r-v+z
                assert z<=a/2 and w>=0 and x+2*w<=1000000-32*c
                assert 12*x+7*w<3880000 and 20*x+19*w<9970000
                chk+=1
    print("slot boundaries",chk)

X=1<<16
def replay():
    N=2*X+2; lp=list(range(N+1))
    for p in range(2,isqrt(N)+1):
        if lp[p]==p:
            for i in range(p*p,N+1,p):
                if lp[i]==i: lp[i]=p
    def factor(n):
        out=Counter()
        while n>1:
            p=lp[n];out[p]+=1;n//=p
        return out
    def divisors(f):
        out=[(1,1,1)]
        for p,e in sorted(f.items()):
            out=[(t*p**i,mu*(1 if i==0 else -1 if i==1 else 0),a*
                 (1 if i==0 else 0 if i==1 else 2**(i-2)))
                 for t,mu,a in out for i in range(e+1)]
        return out
    # At this size use ALL s, Y=7, a thicker toy edge for E and true shifts.
    digest=sha256()
    for h in (-2,2):
        keys=Counter(); index=Counter(); mass=Counter()
        for n in range(X+1,2*X+1,2):
            if lp[n+h]!=n+h: continue
            f=factor(n);s=prod(p**e for p,e in f.items() if p<=7)
            t=n//s
            u=factor(t);divs=divisors(u)
            assert sum(a*prod(i+1 for i in factor(t//d).values()) for d,mu,a in divs)==2**sum(u.values())
            cut=[(d,mu) for d,mu,_ in divs if d*d*s<=X]
            over=[d for d,mu,_ in divs if X<d*d*s<=n]
            assert len(divs)==2*(len(cut)+len(over))-int(isqrt(t)**2==t)
            assert len(divs)==prod(e+1 for e in u.values())
            for d,mu in cut:
                assert t//d==1 or lp[t//d]>7
                keys[s,d]+=1
            ell=sum(f.values())
            A=sum(mu for d,mu,a in divs if d*d<=t)
            if s==1 and max(f.values())==1:
                if ell%2==0: assert A==0
                if ell==1: assert A==1
            Edge=sum(mu for d,mu in cut if d*d*4>X) if s==1 else 0
            if Edge: assert ell>1
            index["rows"]+=1
            index["powers"]+=sum(f.values())>len(f)
            index["root strip"]+=len(over)
            index["signed edge"]+=Edge
            mass["Omega"]+=2**ell
            mass["omega"]+=2**len(f)
            mass["tau"]+=prod(i+1 for i in f.values())
            digest.update(("%s:%s:%s:%s:%s:%s\n"%(h,n,s,ell,A,Edge)).encode())
        print(h,dict(index),"cells",len(keys),sum(keys.values()),dict(mass))
        for key,value in sorted(keys.items()):
            digest.update(("%s:%s\n"%(key,value)).encode())
    print(digest.hexdigest())

if __name__=="__main__":
    words()
    assignments()
    replay()

