"""R88r. Finite CRT, full-record Mellin polynomials, and exact prime-log coefficients.
All checks below are on the stated integers only, not on a limiting error estimate."""
from math import gcd, prod, log, pi
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as R
assert __debug__

def subsets(S):
    return [t for i in range(len(S)+1) for t in combinations(S,i)]

def sign(S):
    return (-1)**len(S)

labels=(3,5,7,11)
def local():
    checked=0
    for p,h,A,B,forced in product(labels,(-2,2),(0,1),(0,1),(0,1,2)):
        for x,y in ((R(1),R(1)),(R(1,3),R(-2,5))):
            if (A and forced==1) or (B and forced==2): continue
            vv=vp=0
            for n in range(p*p):
                if forced==1 and n%(p*p): continue
                if forced==2 and (n+h)%(p*p): continue
                u=1-int(n%p==0)*(1 if A else x)
                v=1-int((n+h)%p==0)*(1 if B else y)
                vv+=u*v
                vp+=u*int((n+h)%p!=0)
            u,v=(1 if A else x),(1 if B else y)
            assert R(vv,p*p)==(1-R(u+v,p) if not forced else R(1-(x if forced==1 else y),p*p))
            if forced!=2:
                assert R(vp,p*(p-1))==(1-R(u,p-1) if not forced else R(1-x,p*(p-1)))
            if x==y==1:
                assert R(vv,p*p)/R(p-1,p)**2==((1-R(1,(p-1)**2)) if not forced else 0)
                if forced!=2: assert R(vp,p*(p-1))/R(p-1,p)==R(vv,p*p)/R(p-1,p)**2
            checked+=1
    print('local polynomial identities checked',checked)

def cofactors(q):
    f=[]
    p=2
    while p*p<=q:
        while q%p==0:
            f.append(p)
            q//=p
        p+=1
    if q>1:f.append(q)
    return tuple(f)

def polynomials():
    # Each term has formal variable d^{-s}; full identities include the
    # squarefree sieve j, forced labels r and ordinary forbidden-set IE a.
    Q=4095
    atom={d:f for d in range(1,Q+1,2) if len(f:=cofactors(d))==len(set(f))}
    expanded=Counter()
    for B in subsets(labels):
        r=prod(B)
        S=set(labels)-set(B)
        for J,A in product(subsets(B),subsets(S)):
            j,a=prod(J),prod(A)
            for d,D in atom.items():
                if not S.isdisjoint(D): continue
                q=r*j//gcd(r*j,d)*d*a
                if q<=Q: expanded[q,r,d]+=sign(J)*sign(A)*sign(D)
    collected=Counter()
    for q in range(1,Q+1,2):
        f=cofactors(q)
        high=tuple(p for p in f if p not in labels)
        if len(high)!=len(set(high)) or any(f.count(p)>2 for p in labels): continue
        y={p for p in labels if p in f}
        J={p for p in y if f.count(p)==2}
        for B in subsets(y):
            if not J.issubset(B):continue
            for T in subsets(B):
                collected[q,prod(B),prod(high)*prod(T)]+=sign(high)*sign(J)*sign(y-set(B))*sign(T)
    assert expanded==collected and all(abs(x)==1 for x in expanded.values())
    print('full polynomials',len({(q,r) for q,r,d in expanded}),'terms',len(expanded))

def table(X,h):
    # formal coordinates are indexed by p (the coefficient of log p).
    def point(n):
        f=cofactors(n)
        k=len(f)
        if len(set(f))!=k:return (),{}, {}, {}
        V=Counter()
        for b in subsets(f):
            if prod(b)**2<n:
                for p in f: V[p]+=sign(b)*(1-2*int(p in b))
        P=Counter({n:1}) if k==1 else Counter()
        E=Counter() if k%2 else V
        assert all(V[p]==E[p]+P[p] for p in f)
        return tuple(p for p in f if p<=labels[-1]), {p:a for p,a in V.items() if a},E,P
    pairs=Counter()
    examples={}
    twin=0
    for n in range(X+1,2*X+1):
        A,u,v,w=point(n)
        B,x,y,z=point(n+h)
        if w and z:twin+=1
        if not u or not x:continue
        assert n%2 and (not z or not B) and (not w or not A)
        for p,q in product(u,x):
            assert v.get(p,0)*y.get(q,0)==u[p]*x[q]-w.get(p,0)*x[q]-u[p]*z.get(q,0)+w.get(p,0)*z.get(q,0)
        if v and y:
            a=sum(k*log(p) for p,k in v.items())
            b=sum(k*log(p) for p,k in y.items())
            if abs(a*b)>1.e-6:
                examples.setdefault((int(a*b>0),bool(A or B)),(n,n+h))
            pairs[A,B]+=a*b/(4*X)
    assert twin>0 and min(pairs.values())<0<max(pairs.values()) and len(examples)>=3
    print('X,h,twins,EE cells',X,h,twin,len(pairs),'examples (+?,nonempty?)',sorted(examples.items()))
    print('EE cell subtotal /X (not /S X): empty',round(pairs[(),()],8),
          'sum |nonempty|',round(sum(abs(x) for k,x in pairs.items() if k!=((),())),8))

if __name__=='__main__':
    local()
    # A true negative empty-cell value at the artificial threshold 11.
    f=cofactors(180557)
    assert f==(13,17,19,43) and cofactors(180559)==(103,1753)
    assert [sum(sign(b)*(1-2*int(p in b)) for b in subsets(f) if prod(b)**2<180557) for p in f]==[-2,-2,-2,2]
    polynomials()
    for h in (2,-2):table(2**15,h)
    print('fixed theta endpoint',1/(3+4/pi),'PASS finite only')
