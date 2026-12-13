"""Replay finite examples, not an estimate of any asymptotic correlation."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

def check_roots():
    count=0
    for t,j in product((F('2.85'),F('2.9')),(F('11.25'),F(12))):
        s=(t-1)**2/(t+j)
        for i in range(-90,91):
            x=s+F(i,1000)
            u=t-1-x; d=j-t+x
            assert x>0 and u>0 and d>0 and u+1+d==j
            disc=u**2-x*(d+2)
            assert disc==(t+j)*(s-x)
            if i<0: assert disc>0
            if i==0:assert disc==0 and u/(d+2)==(t-1)/(j+1)
            if i>0: assert disc<0 and x/(d+2)>((t-1)/(j+1))**2
            count+=1
        assert (16*t>(j-t-2)**2)==(j<12)
    return count

t,g,j=map(F,('.91644309296','.316254','3.570733'))
eta=F('.03'); r=F(6,5); a=t-g
E=(eta-t+3*g)/6
B0=(F('.96')*a+r*r*eta+F('.096')*E-F('.620'))/F('1.944')
assert F('.00019476942090')<B0<F('.00019476942091')
assert r*(t-g*r*r)/(1+r)>F('.251')
def calc(b,u,v,d,e,h):
    assert min(b,u,v,d,e,h)>=0
    assert b+u+v>=t and v+e+h<=g and u+v+d+2*e+h<=j
    D=lambda x:u-x*(d+2*v)+3*x*x*e-2*x**3*h
    P=lambda x:b-2*x*u+(d+2*v)*x*x-2*x**3*e+x**4*h
    return D(1),D(r),P(1),P(r)
e=E+B0/6;v=g-e;u=t-B0-v
k,l,p,q=calc(B0,u,v,0,e,0)
assert k==eta and l<F('-.078') and q==-F('.620') and p<q
u=F('1.02');v=F('.0975')
for b in (0,1):
    k,l,p,q=calc(b,u,v,u*u,u*v,v*v)
    assert min(k,-l)>2*eta
    assert p==(1-u+v)**2-1+b
k,l,p,q=calc(0,t,0,2*t,0,0)
assert p==0<q and k==-t
tested=0
for B in (0,B0):
    for i in range(201):
        x=1+F(i,1000)
        s=x*(2-x); ell=x*x*(3-2*x)
        assert s-ell==2*x*(x-1)**2>=0
        assert 2*(a-B)-2*eta-(12*x-8)*(E+B/6)>1
        w=(1+s)*B-s*a-x*x*eta-(s-ell)*(E+B/6)
        assert w<=-F('.620') and ((w==-F('.620'))==(i==200 and B==B0))
        tested+=1

# A split interval is equivalent to two derivative signs.
strip=0
for A3,A5,A6 in product(range(12),repeat=3):
    A=F(A3,2)
    hi=A+F(3,2)*A5-2*A6-eta
    lo=(A+3*r*r*A5/2-2*r**3*A6+eta)/r
    cond=A>=3*r*A5/2-2*r*(r+1)*A6+(r+1)*eta/(r-1)
    assert (hi>=lo)==cond
    strip+=1
print('models',check_roots(),'strip',strip,'convexity',tested,'sharp threshold',float(B0))

# Two different factorizations: one trial division on the product vs two elementary sieve records.
def count(X):
    N=2*X+2
    om=[0]*(N+1); small=[False]*(N+1)
    C=X**53  # p > X^.265 is exactly p^200 > X^53.
    for p in range(2,N+1):
        if not om[p]:
            q=p
            while q<=N:
                for n in range(q,N+1,q):
                    om[n]+=1
                q*=p
            if p<100 and p**200<=C:
                for n in range(p,N+1,p):small[n]=True
    assert 100**200>C and (2*X+2)**50 < X**53
    # Independent prime list for trial division of the product.
    cand=bytearray([1])*(N+1)
    for i in range(2,isqrt(N)+1):
        if cand[i]:
            cand[i*i::i]=bytes(len(cand[i*i::i]))
    primes=[i for i in range(2,N+1) if cand[i]]
    b=[[0]*4 for i in range(4)]
    rows=[0]*7
    for n in range(X+1,2*X+1):
        if not small[n] and not small[n+2]:
            b[om[n]][om[n+2]]+=1
        m=n*(n+2);w=0
        for u in primes:
            if u*u>m: break
            if m%u==0 and u<100 and u**200<=C:
                w=-1;break
            while m%u==0: m//=u;w+=1
        if w<0: continue
        if m>1:
            if m<100 and m**200<=C:continue
            w+=1
        rows[w]+=1
    assert rows==[sum(b[i][k-i] for i in range(1,4) if 1<=k-i<=3) for k in range(7)]
    return rows[2:]
for X in (120000,):
    print('illustration only: X and A2..A6 raw counts',X,count(X))
