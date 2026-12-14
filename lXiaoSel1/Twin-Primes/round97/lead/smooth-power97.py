"""R97z.5-6 checks: exponents, subset phases, p-adic restoration, live regrouping.
The finite ramps and exponents below are deliberately toy algebra checks.
They prove no asymptotic sieve claim.
"""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
from math import prod

digest=sha256()
def note(*v):digest.update((repr(v)+'\n').encode('ascii'))
def subsets(s):
    ans=[()]
    for p in s:ans += [a+(p,) for a in ans]
    return ans
def sign(s):return (-1)**len(s)
def exponents():
    n=h=0
    for k,b in product(range(1,100),repeat=2):
        for r in ([k,50] if k<50 else [k]):
            a=max(r,b)
            e=3*a-200-r
            if b<=k:e=min(e,k+b-200)
            if 3*b<200+r:
                assert e<0;n+=1
            if 2*b<100+r:
                assert e<b-100;h+=1
    return n,h
def phases():
    # Modulus 4. Gaussian integers exactly representable at these sizes.
    u=(1,1j,-1,-1j)
    n=miss=0
    for f,g,t in product(range(4),repeat=3):
        for H in product(range(3),repeat=5):
            s=tuple(i+1 for i,h in enumerate(H) if h==1)
            d=tuple(i+1 for i,h in enumerate(H) if h==2)
            Z=lambda p:1+(1-u[(p*f)%4])*(1-u[(-p*g)%4])
            chi=lambda p:u[(p*t)%4]
            for k in (0,1):
                def atom(p):return Z(p) if k else 1
                left=sum(sign(d+r)*prod(map(atom,d+r))*chi(sum(d+r)) for r in subsets(s))
                right=sign(d)*prod(atom(p)*chi(p) for p in d)*prod(1-atom(p)*chi(p) for p in s)
                assert left==right
                if t==0 and s and k==0:assert right==0;miss+=1
                n+=1
                note(n,int(right.real),int(right.imag))
    return n,miss
def restore():
    P=(5,7,11,13,17,19,23)
    n=0; maxerr=0
    for r in subsets(P):
        total=F(0)
        for a in subsets(tuple(p for p in P if p not in r)):
            s=r+a
            phi=prod(p-1 for p in s)
            V=prod(1-F(1,p if p in s else p-1) for p in P)
            total+=V/phi;n+=1
        expected=prod(F(1,p) if p in r else 1-F(1,p*(p-1)) for p in P)
        assert total==expected
        approx=F(1,prod(p-1 for p in r))
        maxerr=max(maxerr,abs(total/approx-1))
        note(total)
    return n,maxerr
def live():
    X=2**18
    a=[0]*(2*X+3)
    for p in range(2,len(a)):
        if not a[p]:
            for n in range(p,len(a),p):a[n]=p
    def factors(n):
        s=[]
        while n>1:
            p=a[n];n//=p
            if n%p==0:return ()
            s.append(p)
        return tuple(s)
    # floor(256 log_X p), computed exactly, then added tensorially.
    from functools import lru_cache
    @lru_cache(None)
    def v(p):return ((p**256).bit_length()-1)//18
    def V(s):return sum(map(v,s))
    def C(q):
        def R(r):return sum(sign(d)*max(0,122-V(d))**2 for d in subsets(r))
        return sign(q)*(sum(R(r)**2 for r in subsets(q))-2*122**4)
    def step(v,eta):
        x=min(max(2*v-eta,0),eta)
        return (3*eta-2*x)*x*x*(128//eta)**3
    for h in (-2,2):
        nrow=splits=hit=endpoint=mixed=0
        for n in range(X+1,2*X+1,2):
            if a[n+h]!=n+h:continue
            row=factors(n)
            if not row or min(row)<=3:continue
            s=tuple(p for p in row if p<=23)
            dk=tuple(p for p in row if p>23)
            nrow+=1
            if len(s)>=2 and dk:mixed+=1
            g=[0]*5
            for q in subsets(row):
                c=C(q);t=V(q)-128
                if len(q)==1 and t>=0:assert c==0
                for i in range(5):g[i]+=c*step(t,128>>i)
                splits+=1
            if g[0]!=g[-1]:hit+=1
            if g[-1] and a[n]!=n:endpoint+=1
            sums=[0]*4
            for d in subsets(dk):
                for r in subsets(s):
                    c=C(r+d)
                    t=V(r+d)-128
                    for i in range(4):
                        e=128>>i
                        sums[i]+=c*(step(t,e//2)-step(t,e))
            assert all(t==g[i+1]-g[i] for i,t in enumerate(sums))
            assert sum(sums)==g[-1]-g[0]
            note(h,n,g,sums)
        print(h,nrow,splits,mixed,hit,endpoint)
if __name__=='__main__':
    print('regimes',exponents());print('phases',phases());print('CRT',restore())
    live();print(digest.hexdigest())

