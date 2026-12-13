"""Arithmetic and local checks only for odd-cylinder.md; standard library."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod
from collections import Counter
assert __debug__
rng=Random(15151)
# Gaussian rational pairs with i^2 = -1; epsilon^2 = z-z^2 formal.
I=(F(0),F(1));one=(F(1),F(0));zero=(F(0),F(0))
def cm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def norm2(a):return sum(v*v for v in a)
def sc(a,b):return a[0]*b,a[1]*b
def av(a,b):return sc(add(a,b),F(1,2))
def check_complex(z):
    assert norm2(z)==1
    e2=sub(z,cm(z,z))
    assert norm2(e2)==norm2(sub(one,z))
    # Formal averaging of R=z+-epsilon.
    plus=z,one;minus=z,sc(one,-1)
    def sq(r):
        a,b=r
        return add(cm(a,a),cm(e2,cm(b,b))),sc(cm(a,b),2)
    assert tuple(av(a,b) for a,b in zip(plus,minus))==(z,zero)
    assert tuple(av(a,b) for a,b in zip(sq(plus),sq(minus)))==(z,zero)
    # Over a true local prime, expectation of two formal factors is
    # exactly equal to tilting the selected indicator only once.
    p=179
    a=F(1,p-1);b=-p*a
    for x,y in product((0,1),repeat=2):
        def corr(r):
            m,n=r
            return add(cm(add(sc(one,a),sc(m,b*x)),add(sc(one,a),sc(m,b*y))),sc(cm(e2,cm(n,n)),b*b*x*y))
        assert av(corr(plus),corr(minus))==add(sc(one,a*a),sc(z,(a+b*x)*(a+b*y)-a*a))
for k in range(-15,16):
    check_complex((F(1-k*k,1+k*k),F(2*k,1+k*k)))
print('Gaussian formal R, selected once:',31,'points, 4 indicator choices')
def cut(y):return min(1,max(0,(y+2)/4))
def case(t):
    r=len(t);total=sum(t)
    masks=[(sum(x for i,x in enumerate(t) if m>>i&1),(-1)**m.bit_count()) for m in range(1<<r)]
    # t integers with total 5000, denominator of log sizes 5000.
    W=(1 if r==1 else 0)-sum(sign*cut(F(total-2*d,5)) for d,sign in masks)
    bal=any(F('.4986')*total<=d<=F('.5014')*total for d,_ in masks)
    if r==1 or r%2==0:assert W==0
    elif not bal:
        assert W==-sum(s for d,s in masks if 2*d<total)
        if min(t)<=F('.0028')*total or max(t)>=F('.4986')*total:assert W==0
        elif r==3:assert W==2
    return r,bal,W
cnt=Counter()
for r in range(1,11):
    for _ in range(75):
        y=sorted([0]+rng.sample(range(1,5000),r-1)+[5000])
        cnt[case([v-u for u,v in zip(y,y[1:])])]+=1
for t in [[1000]*5,[1650,1660,1690],[1,2000,1000,1000,999],[2350,14,920,1010,706],[2320,4,1,5,2670]]:
    cnt[case(t)]+=1
assert cnt[(3,False,2)] and cnt[(5,False,-6)]
assert F(1)/F('.0028')//1==357
print('parity and complement cancellation',sum(cnt.values()),'profiles')
def E(s,v,a):return F('2.5')*s+F('3.5')*v+a
for v,a in product(map(F,['.0415','.04265']),map(F,['.4986','.5'])):
    for s in map(F,['.4999','.5001','.53992']):
        assert s-v<=F('.49842')<min(a,1-a)
        assert E(s,v,a)<=F('1.999075')
        if s<=F('.5001'):assert E(s,v,a)<=F('1.899525')
        assert s+v+a-1>=F('.04000')
print('12 worst-corner gate checks passed')
def divs(x):
    a={0}
    for y in x:a.update({u+y for u in a})
    return a
def test(x):
    S=divs(u for u in x if u>5)
    a=max(d for d in S if d<=4265)+sum(u for u in x if u<=5)
    D=divs(x)
    if any(4151<=d<=4260 for d in D):assert a>=4151
    if a>4150:assert any(4150<=d<=4265 for d in D)
    return a>=4151
for _ in range(150):
    x=[rng.randint(1,5) for _ in range(6)]+[rng.randint(1,3000) for _ in range(9)]
    test(x)
assert test([9642]*3+[10382]*2+[4151])
assert not test([9642]*3+[12457]*2)
print('selector sanity cases:',152)