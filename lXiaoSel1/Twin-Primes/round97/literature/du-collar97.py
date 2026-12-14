"""R97-L44. Exact integer / residue checks, no asymptotic assertions."""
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
from math import log, exp, lgamma
def S(t):
    if t<=0: return 0.
    if t>=1: return 1.
    a,b=exp(-1/t),exp(-1/(1-t))
    return a/(a+b)
def hh(x,d):
    return (.5-x)*S(2-abs(x-.5)/d)
def w(x,d):
    return .5-x-hh(x,d) if x<.5 else 0.
def fs(y):
    return max(0.,1-y/.48)**3
for h in (-2,2):
    hits=pp=prime=rep=0
    count=Counter()
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h: continue
        hits+=1
        a=fac(n); b=divs(n); c=len(set(a))
        if len(a)==1: prime+=1
        elif c==1: pp+=1
        if c<len(a): rep+=1
        v=[(mu(t),mu(n//t),log(t)/log(n),log(t)/log(X)) for t in b]
        R=sum(md*fs(y) for md,me,x,y in v)
        for d in (4.e-5,.035):
            M=sum(md*w(x,d) for md,me,x,y in v)
            G=sum(me*w(x,d) for md,me,x,y in v)
            H=sum(md*hh(x,d) for md,me,x,y in v)
            L=1/len(a) if c==1 else 0.
            assert abs(M-G+H-L)<2e-13
            assert abs((M-G)*R*R+H*R*R-L*R*R)<2e-12
            if len(a)==1: assert M==.5 and G==-.5 and H==0 and R==1
            if len(a)==c:
                assert abs(G-(-1)**c*M)<2e-13
                if c%2==0:assert abs(H)<2e-13
            if abs(H)>1e-10:count[d]+=1
    print('h, rows,primes, higher p powers, repeated, collar counts',h,hits,prime,pp,rep,count)
# Polarized release tested on rational macro/micro grids, enlarged
# delta as well as a narrow one. No sieve asymptotic is tested here.
from itertools import combinations_with_replacement
def diff(Y,x,f):
    if not Y: return f(x)
    return diff(Y[1:],x,f)-diff(Y[1:],x+Y[0],f)
for d in (4.e-5,.035):
    Y=(d/10,d/2,d,2*d,.07,.24,.5-d/4)
    tests=tight=0
    def hf(t):return hh(t,d)
    def FF(t):return hf(t)/t if t else 0.
    for j in range(1,8):
        for a in combinations_with_replacement(Y,j):
            if sum(a)>1:continue
            A=diff(a,0,hf)
            B=[diff(a[:i]+a[i+1:],y,FF) for i,y in enumerate(a)]
            assert abs(A+sum(x*y for x,y in zip(a,B)))<2.e-13
            wt=[min(1,(y/d)**.25) for y in a]
            W=(1+sum(y<d for y in a)*d)*prod(wt)
            assert A*A/W<=sum(y*t*t*u for y,t,u in zip(a,B,wt))/prod(wt)+1.e-11
            tight+=abs(A)>1e-10
            tests+=1
    print('release and micro CS',d,tests,tight)
F=1-(1+log(log(2)))/log(2)
assert .08607132<F<.08607134
for D in (12,100,1000,10000,10**5):
    K=int(D/log(2)); a=-2*D+K*log(2*D)-lgamma(K+1)
    b=-1.5*D+K*log(2**.5*D)-lgamma(K+1)
    assert abs(a-b)<.35
    assert -2<a+F*D+.5*log(D)<0
print('Stirling exponent',F)
# True nonzero collars at the actual width in a deterministic family.
d=4.e-5
for h in (-2,2):
    count=0
    for a in range(2001,4001,2):
        n=a*(a+2)
        if any((n+h)%p==0 for p in range(2,isqrt(n+h)+1)):continue
        ds=[b*c for b in divs(a) for c in divs(a+2)]
        def mm(x):
            return mu(x) if x<=2*X else mu(n//x)*mu(a)*mu(a+2)
        # The complement rule in mm requires n squarefree here.
        if mu(a)*mu(a+2)!=-1: continue
        V=[(mm(t),mm(n//t),log(t)/log(n)) for t in ds]
        H=sum(md*hh(x,d) for md,me,x in V)
        M=sum(md*w(x,d) for md,me,x in V)
        G=sum(me*w(x,d) for md,me,x in V)
        assert abs(H)>1.e-6 and abs(M-G+H)<1.e-12 and abs(G+M)<1.e-12
        count+=1
    assert count>0
    print('actual narrow witnesses',h,count)

