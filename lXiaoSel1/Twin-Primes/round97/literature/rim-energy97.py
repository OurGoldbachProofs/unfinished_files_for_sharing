"""R97-L40. Exact integer / residue checks, no asymptotic assertions."""
from fractions import Fraction as F
from math import prod, isqrt
from collections import Counter
from itertools import product
X=1<<17
lp=list(range(2*X+3))
for i in range(2,isqrt(2*X+2)+1):
    if lp[i]==i:
        for j in range(i*i,len(lp),i):
            if lp[j]==j: lp[j]=i
def fac(n):
    f=[]
    while n>1:
        f.append(lp[n]); n//=lp[n]
    return f
def mu(n):
    f=fac(n)
    return (-1)**len(f) if len(set(f))==len(f) else 0
def divs(n):
    a=[1]
    for p,k in Counter(fac(n)).items():
        a=[d*p**e for d in a for e in range(k+1)]
    return a
from math import gcd,log
from cmath import exp,phase
def li(n): return (-1)**len(fac(n))
for h in (-2,2):
    c=Counter()
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h: continue
        fn=fac(n); top=fn[-1]
        A=sum(mu(a) for a in divs(n) if a*a<n)
        for d in set(fn):
            if not d*d<n<=(8*d)**2 or n%(d*d)==0:continue
            m=n//d
            pairs=[e for e in divs(m) if d*d*e*e<n]
            tot=0
            for e in pairs:
                for f in pairs:
                    g=gcd(e,f);a=e//g;b=f//g;r=m//(g*a*b)
                    assert gcd(a,b)==1 and m==g*a*b*r
                    for i,j in product(range(2),repeat=2):
                        w=mu(b*r if i else g*a)*mu(a*r if j else g*b)
                        assert w==mu(m//e if i else e)*mu(m//f if j else f)
                        assert li(n)*w==-li(g*a*b)*li(r)*w
                        tot+=w
                    c["tuples"]+=1
            assert tot==A*A
            c['label']+=1
            if d==top:
                c['maximal']+=1
                c['even' if li(n)==1 else 'odd']+=tot
                c['signed']+=li(n)*tot
            else:
                p=top;E=m//p
                if E==1: assert not tot
                else:
                    assert A==-sum(mu(j) for j in divs(E) if (d*j)**2<n)-sum(mu(j) for j in divs(E) if (p*j)**2<n)
                    c['overlap']+=1
    assert c['signed']==c['even']-c['odd'] and c['even']*c['odd']>0
    print("true",h,dict(c))
ct=0
for r in range(1,601,2):
    for k in range(1,201,2):
        assert mu(r)*(gcd(r,k)==1)==sum(mu(r//d) for d in divs(r) if set(fac(d))<=set(fac(k)))
        assert li(r)==sum(mu(r//d) for d in divs(r) if isqrt(d)**2==d)
        ct+=1
print('mobius and Liouville',ct)
count=0;err=0
for p in (3,5,7,11,13,17,29):
    for sigma,xi in product((0,.25,1,2),(.01,.2,1.5,5,111)):
        s=sigma/2+1j*xi;x=exp(-s*log(p))
        wm=wp=wx=1-1/(p-1)
        for k in range(1,45):
            d0=1-x;d1=x**k-x**(k-1)
            wm+=abs(d0)**2/p**k
            wp+=abs(d1)**2/p**k
            wx+=(-1)**k*d0*d1.conjugate()/p**k
        for w,den in ((wm,p-1),(wp,p-p**(-sigma)),(wx,p+x.conjugate())):
            err=max(err, abs(w-(1-1/(p-1)+abs(1-x)**2/den)))
            count+=1
        assert abs(wx)<=wm+1e-13 and abs(phase(wx))<=1/(p-1)
        if sigma==0:assert abs(wm-wp)<1e-13
assert err<1e-13
print('spectral',count,err)
for p in (3,5,7):
    for h in (-2,2):
        for j in range(3):
            den=p**4
            xs=[u for u in range(den) if (u*p**j+h)%p]
            for k in range(1,4):
                frac=F(sum(u%p**k==0 for u in xs),len(xs))
                assert frac==(F(1,(p-1)*p**(k-1)) if j==0 else F(1,p**k))
print('local CRT',54)
legs=Counter()
for occ in product(range(3),repeat=8):
    chosen=None
    for col in range(4):
        left,right=occ[2*col:2*col+2]
        if left*right:
            chosen=col; multiplicity=left*right
            after=list(occ);after[2*col]-=1;after[2*col+1]-=1
            assert (after[2*col]+1)*(after[2*col+1]+1)==multiplicity
            break
    legs[chosen]+=1
print('four branches',dict(legs))
