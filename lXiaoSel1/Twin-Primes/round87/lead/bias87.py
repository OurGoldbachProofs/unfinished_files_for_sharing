"""R87: independent true prime list, exact beta=0. Only Python stdlib.
The cut 64 and one degree-two graph test algebra, not X asymptotics."""
from fractions import Fraction as F
from math import isqrt,log,sqrt
assert __debug__
X=2**21
p=257
m=p-1
assert (4*p)**2<=X<(8*p)**2 and 64**4<=p**3<128**4
# Construct two lists by enumerating ordered prime factors, no stored SPF.
def inputs():
    isprime=bytearray([1])*(2*X+1)
    isprime[0:2]=b'\0\0'
    for i in range(2,isqrt(2*X)+1):
        if isprime[i]: isprime[i*i::i]=bytes(2*X//i-i+1)
    lo,hi,w,z=[X**u for u in (161,170,206,460)]
    a=[0]*p
    c=[0]*p
    counts=[0]*4
    for i in range(X+1,2*X+1):
        if isprime[i]: a[i%p]+=1
    counts[0]=sum(a)
    c=[-2*x for x in a]
    for r in range(2,isqrt(2*X)+1):
        if not isprime[r]:continue
        t=r**1000
        lab=1 if lo<t<=hi else 2 if w<t<=z else 3 if z<t else 0
        if not lab:continue
        for s in range(max(r,X//r)+1,2*X//r+1):
            if isprime[s]:
                c[r*s%p]+=1+(lab==3)
                counts[lab]+=1
    assert counts==[140336,15177,146718,28523]
    print('counts, doubled signed mass',counts,sum(c))
    return a,c
def cert():
    for j in range(1,1200):
        q=1+j*p*2**190
        if pow(5,(q-1)//2,q)!=q-1:continue
        # Every prime divisor of q is 1 mod 2^190.
        assert q<2**380
        omega=pow(5,(q-1)//m,q)
        z=next(pow(a,(q-1)//p,q) for a in range(2,100) if pow(a,(q-1)//p,q)!=1)
        assert pow(omega,m//2,q)==q-1 and pow(z,p,q)==1
        print('q,omega,z',q,omega,z)
        return q,omega,z
    raise AssertionError
A,C=inputs()
Q,om,z=cert()
U=[pow(3,k,p) for k in range(m)]
assert len(set(U))==m
W=[pow(om,j,Q) for j in range(m)]
Z=[pow(z,j,Q) for j in range(p)]
# Explicit count-to-character transformation.
def unit(v,sign):
    t=[sum(w*Z[sign*x*u%p] for x,w in enumerate(v))%Q for u in U]
    return [sum(y*W[-sign*i*j%m] for j,y in enumerate(t))%Q for i in range(m)]
def sqnorm(v):
    return p*(sum(x*x for x in v[1:])-F(sum(v[1:])**2,m))
Ahat=unit(A,1)
Cbar=unit(C,-1)
base=sqnorm(A)*sqnorm(C)/4
den=2*m*m
ub=m**5*sum(map(abs,A))*sum(map(abs,C))
assert 2*ub**2<Q
print('norm product squared',base)
def lift(n):
    t=(n+Q//2)%Q-Q//2
    return t
def experiment(h):
    G=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
    raw={(i,j):Ahat[i]*Cbar[j]*G[(i-j)%m]%Q
         for i in range(1,m) for j in range(1,m) if (i-j)%4}
    prev=None
    for name,yes in [
        ('relative',lambda i,j:True),
        ('+product',lambda i,j:(i+j)%4),
        ('+2:3',lambda i,j:(2*i-3*j)%4),
        ('+graph',lambda i,j:not (j%4==2 and i==(2*j)%m)),
        ('symmetric',lambda i,j:(i-j)%2==0)]:
        raw={(i,j):v for (i,j),v in raw.items() if yes(i,j)}
        occ=[0]*m; bins=[0]*m
        for (i,j),v in raw.items():
            occ[(i+j)%m]+=1
            bins[(i+j)%m]+=v
        # Invariant under joint multiplication of (i,j) by units mod m;
        # complex conjugation is simultaneous negation, including h -> h
        # because U can be negated in each of the 3 finite sums.
        num=lift(sum(bins))
        e2=lift(sum(t*bins[-k] for k,t in enumerate(bins)))
        assert abs(num)<=ub and 0<=e2<=ub**2
        val=F(num,den)
        en=F(e2,den**2)/base
        sig2=val**2/base
        r=sum(bool(x) for x in occ)
        assert sig2<=r*en
        if name=='relative':assert en==F(436364952224897,135236618484645888)
        if name=='+graph':assert len(raw)==prev-64
        print('h,stage,count,r,full,energy,variance',h,name,len(raw),r,val,en,m*en-sig2)
        print(' signed/norm, sqrt(r*E), L*sqrt(r*E), variance/norm^2 ~',
              *('%.9g'%x for x in (float(val)/sqrt(base),sqrt(r*en),log(X)*sqrt(r*en),m*en-sig2)))
        prev=len(raw)
        if name=='+graph':direct=(val,en,sig2)
    return direct,(val,en,sig2)
plus=experiment(2)
minus=experiment(-2)
assert plus[1]==minus[1] and plus[1][0]==(plus[0][0]+minus[0][0])/2

# Exact p^3 sharpness check in residue classes; no floating angles.
for p0 in [3,5,7,11]:
    q0=p0**3
    support=list(range(1,q0,p0))
    # h=2, phase v(z-1)^2/q0. When z=1 mod p0 it is constant
    # on the support. When z=-1 mod p0 the complete sum is zero.
    assert all(((v-1)*(w-1)**2)%q0==0 for w in support for v in support)
    assert all((w-1)**2%p0 for w in range(p0-1,q0,p0))
    print('cube, exact energy, variance of one scaled match',q0,F(1,p0-1),p0**2-1)
print('PASS (exact fractions; decimals diagnostic only).')
