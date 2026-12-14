"""R97-L21. Ordinary probability constants and finite exact incidence identities."""
from fractions import Fraction as F
from math import factorial, comb, isqrt
import random
import mpmath as mp
mp.mp.dps=42
m=mp.log(2)
def I(x):return x-1-mp.log(x)
assert I(m)>mp.mpf('.05966')
for b in [0,mp.mpf('.2'),mp.mpf('.306')]:
    assert abs(I(2*(m+b))-I(m+b)-b)<mp.mpf('1e-38')
    assert I(m+b)>0
h=100
C=mp.exp(-mp.euler/2)/mp.gamma(mp.mpf('1.5'))
lim=h**mp.mpf('.5')*mp.exp(mp.quad(lambda y:mp.expm1(-h*y)/y,[0,mp.mpf('.01'),1])/2)
assert abs(C*mp.gamma(mp.mpf('1.5'))-lim)<mp.mpf('1e-38')
assert abs(C**2/4-mp.exp(-mp.euler)/mp.pi)<mp.mpf('1e-39')
print("incidence mass /2^l, upper coefficient, fixed exponent:",*[float(z) for z in (C**2/4,C**2/4*mp.mpf('3.243310'),I(m))])
for l in range(5,41):
    S=lambda a:F(1,factorial(a-1))
    assert sum(S(j)*S(l-1-j) for j in range(1,l-1))==F(2**(l-3),factorial(l-3))
    assert sum(S(j)*S(l-1-j)*(-1)**j for j in range(1,l-1))==0
    assert sum(S(a)*S(b)*S(c)*S(l-1-a-b-c) for a in range(1,l-3) for b in range(1,l-2-a) for c in range(1,l-1-a-b))==F(4**(l-5),factorial(l-5))
print("binomial, signed and four-color coefficients verified to 40.")
def divisions(x):
    s=sum(x)
    t=x[0]
    T=s-t
    # We can work over integer products below, or integer masses on a grid here.
    parts=[0]
    for p in x[1:]:parts.extend([v+p for v in parts])
    z=[i for i,p in enumerate(parts) if s-2*t<2*p<s]
    d=lambda i,j: min(parts[i^j],T-parts[i^j])
    if len(z)<2:return (0,0)
    largest=max(d(i,j) for i in z for j in z)
    if largest<32*t:return (0,0)
    for i in z:
        assert max(d(i,j) for j in z)*2>=largest
    a=next(i for i in z if max(d(i,j) for j in z)==largest)
    b=next(j for j in z if d(a,j)==largest)
    u,w=parts[a],parts[b]
    cells=[parts[a&~b],parts[a&b],parts[b&~a],T-parts[a|b]]
    assert min(cells)*8>=largest and abs(cells[1]-cells[3])<=t and abs(cells[0]-cells[2])<t
    return (len(z),1)
r=random.Random(88)
stats=[divisions([r.randrange(1,10)]+[r.randrange(20,201) for k in range(9)]) for j in range(126)]
assert sum(t[1] for t in stats)>0
print("exceptional constructed masses, incidences:",sum(t[1] for t in stats),sum(t[0] for t in stats))
X=2**17
Q=2*X+3
spf=list(range(Q))
for p in range(2,isqrt(Q-1)+1):
    if spf[p]==p:
        for i in range(p*p,Q,p):
            if spf[i]==i:spf[i]=p
def factors(u):
    ps=[]
    while u>1:
        p=spf[u]
        ps.append(p)
        u//=p
        if u%p==0:return []
    return ps
for h0 in (-2,2):
    cnt=pos=neg=num=bad=0
    for n in range(X+1,2*X+1):
        if spf[n+h0]!=n+h0:continue
        v=factors(n)
        if len(v)<3:continue
        p=v[0]
        m=n//p
        subsets=[(1,1)]
        for q in v[1:]:subsets.extend([(d*q,-s) for d,s in subsets])
        good=[i for i,(d,s) in enumerate(subsets) if d*d<n<(d*p)**2]
        assert sum(subsets[i][1] for i in good)==sum(s*(int(d*d<n)-int(d*d*p*p<n)) for d,s in subsets)
        if not len(v)%2:assert not sum(subsets[i][1] for i in good)
        pos+=sum(subsets[i][1]==1 for i in good)
        neg+=sum(subsets[i][1]==-1 for i in good)
        cnt+=int(bool(good))
        A=max((min(subsets[i^j][0],m//subsets[i^j][0]) for i in good for j in good),default=1)
        if A**8>=n:
            bad+=1
            num+=len(good)
            assert all(max(min(subsets[i^j][0],m//subsets[i^j][0]) for j in good)**16>=n for i in good)
    print('true shift, active rows, +/- incidences, exceptional at 1/8 (rows,incidences):',h0,cnt,pos,neg,bad,num)

