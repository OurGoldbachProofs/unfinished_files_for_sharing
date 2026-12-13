"""Rational and finite tests for JO and SP. No network; no asymptotic inference."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

def H(x,y,r):return x*x+y*y+2*r*x*y

def sharp(d,h,t,r):
    p=(d-h)//2
    q=d-h-p
    a=t/(1-t)
    if h or r<=F(p,q):
        det=p*q+F(h*d)/(1-r*r)
        u=d*(q+h/(1-r))/det
        v=d*(p+h/(1-r))/det
        A=(u,F(0))
        B=(F(0),v)
        C=((u-r*v)/(1-r*r),(v-r*u)/(1-r*r))
        assert min(C)>=0 and (not h or min(C)>0)
        assert r*u<=v and r*v<=u
        cost=u+v-2*(1+r)
    else:
        c=r*q/p-1
        b=min(a,c)
        A=(F(d,p),-b)
        B=(F(0),(d+p*b)/q)
        C=()
        al=A[0]+r*A[1]
        be=B[1]
        assert r*be<=al and r*A[0]+A[1]-be==d*(c-b)/q>=0
        assert b==c or a==b
        cost=F(d,p)+F(d,q)-2*(1+r)-F(p,q)*(2*b*c-b*b)
    T=[tuple(t+(1-t)*v for v in z) for z in [A]*p+[B]*q+[C]*h]
    assert min(min(z) for z in T)>=0
    assert all(sum(z[i] for z in T)==d for i in (0,1))
    assert sum(min(z)>t for z in T)==h
    cost*=(1-t)**2
    assert sum(H(x-1,y-1,r) for x,y in T)==d*cost
    return cost

def compositions(total,n):
    if n==1:
        yield (total,)
        return
    for k in range(total+1):
        for z in compositions(total-k,n-1):yield (k,)+z
sharp_n=grid_n=0
for d in range(2,18):
    for r in map(F,['-9/10','-1/3',0,'1/5','1/2','3/4','9/10','99/100']):
        for t in map(F,[0,'1/4','1/2','2/3']):
            bounds=[sharp(d,h,t,r) for h in range(d)]
            assert all(x>y for x,y in zip(bounds,bounds[1:]+[0]))
            sharp_n+=d
            if d>4 or t not in (0,F(1,2)) or r not in (F(-1,3),F(0),F(3,4)):continue
            # Each unscaled row here has integer sum 2d. Check all such pairs.
            for X,Y in product(compositions(2*d,d),repeat=2):
                h=sum(min(x,y)>2*t for x,y in zip(X,Y))
                actual=sum((x-2)**2+(y-2)**2+2*r*(x-2)*(y-2) for x,y in zip(X,Y))
                assert h==d or actual>=4*d*bounds[h]
                grid_n+=1
assert sharp(3,0,F(1,4),F(3,4))==F(1,2)
print('sharp, exhaustive',sharp_n,grid_n)
# Sum-vector + parity is uniform on every pair of free positions.
codes=branches=0
for m in (4,8,16):
    for a in range(m):
        for b in range(a):
            counts=[0]*(2*m)
            for u,v in product(range(m),repeat=2):
                parity=((u&a).bit_count()+(v&b).bit_count())&1
                counts[2*(u^v)+parity]+=1
            assert set(counts)=={m//2}
            codes+=1
    for x,y in product(range(1,6),repeat=2):
        p,q=F(x,20*m),F(y,20*m)
        z=p*q
        for u in (p,q):
            active=2*m*(u-z)
            assert 0<=active<=1-z and z+active/F(2*m)==u
            assert z*z+2*z*active/F(2*m)+active*active/F(2*m*m)<=2*u*u
            branches+=1
m=4
def col(t):
    a=b=0
    for i,x in enumerate(t):a^=x;b^=(x&i).bit_count()&1
    return (1 if b else -1) if a==0 else 0
count=0
for t in product(range(m),repeat=m):
    for i in range(m):
        line={col(t[:i]+(x,)+t[i+1:]) for x in range(m)}
        assert len(line- {0})==1
        count+=1
print("two-free maps, labels, lines",codes,branches,count)
# A different toy box: Q=4. Both heavy columns need not hit at the same value.
def prime(n):
    if n<2:return False
    if n in (2,3):return True
    if n%2==0 or n%3==0 or pow(2,n-1,n)!=1:return False
    return all(n%r and n%(r+2) for r in range(5,isqrt(n)+1,6))
def example():
    b,h,c=1019,1237,503
    assert all(prime(z) for z in (b,h,c))
    C=6*b*h*c
    P=[i for i in range(23,98) if prime(i)]
    T=[i for i in range(101,450) if prime(i)]
    for x,y in product(P,T):
        if not prime(C*x*y-1): continue
        for z in P:
            if x==z or (z-x)%4:continue
            V=[w for w in T if w!=y and (w-y)%4==0]
            vals=[[w for w in V if prime(C*z*w+s)] for s in (-1,1)]
            if all(vals) and not set.intersection(*map(set,vals)):
                return b,h,c,x,y,z,len(V),vals
ex=example()
assert ex
print("toy b,h,c,old1,old2,new1,denominator,successes -/+:",ex)
