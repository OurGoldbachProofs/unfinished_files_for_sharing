"""Countermodel bounds use integers/Fractions, not estimated prime densities."""
from itertools import permutations
from collections import Counter
from fractions import Fraction as Q
from math import comb,factorial
from coupon47 import signed_subsets, group

t=Q(533,1000); c=1-t; N=29; M=16
loss=N*t**(N-1)
p=1-loss+comb(N,2)*(2*t-1)**(N-1)
refund=comb(16,8)*Q(2304,10000)**8*(1-16*(1-Q(233,640))**7)/2**15
assert 1>p>1-loss and Q(64,100)**29>loss and Q(2,3)**29>loss and refund>loss
assert 0<loss<Q(65,10**8) and refund>Q(1,10**6)
def shortfall(x): return (1-x)**29+x**29+loss+Q(1,2**15)
a=Q(1,75);b=Q(1,7)
l=1-shortfall(b)
wl=2*l*(Q(10,7)-Q(8,35))
ul=8*((b-a)*(1-loss-Q(1,2**15)-b**29)-((1-a)**30-(1-b)**30)/30)
uh=8*(b-a)+16*Q(7,10)*(3*((1-a)**30-(1-b)**30)/30+(loss+Q(3,2**15))*(b-a))
assert sum(Q(7,10)**i/factorial(i) for i in range(5))>2
assert 2*l>Q('1.976') and wl>Q('2.37') and ul>Q('.85') and uh<Q('1.79')
assert Q(6094,10000)<2*l*(Q(1,2)-Q('.265'))*4
def cells(bmarks,raw):
    def check(r):
        hist=Counter(group(raw,perm) for perm in permutations(range(len(raw))))
        S=sum(raw);b=len(bmarks)
        assert sum(bmarks)+S==1000
        assert sum(sorted(bmarks+raw)[-r:])<467
        w=533-sum(bmarks)
        # All the low marked subset coefficients on the event vanish.
        t=Counter();cc=[0]*8
        for y,mult in hist.items():
            z=(-r)**len(y)
            for u in range(1<<len(y)):
                ys=tuple(e for i,e in enumerate(y) if (u>>i)&1)
                if sum(ys)<=w:t[ys]+=mult*z
            hh=signed_subsets(y)
            for j in range(1,9):cc[j-1]+=mult*z*sum(s*(S-x)**j for x,s in hh)
        assert not any(t.values())
        for j in range(1,9):
            a=sum(u**j for u in raw)
            b=sum((u+v)**j-u**j-v**j for i,u in enumerate(raw) for v in raw[:i])
            assert cc[j-1]==factorial(len(raw)-1)*(-a if r==1 else 2*(b-a))
        return len(t),8
    return [check(r) for r in (1,2)]
def show(z):return z*10**12//1
print('floor times 1e12; p,loss,refund,max miss margins',*(show(q) for q in (p,loss,refund,Q(64,100)**29-loss,Q(2,3)**29-loss)))
print('2l, W/U2 lower, U upper',*(show(q) for q in (2*l,wl,ul,uh)))
rows=[((),(75,115,130,145,160,175,200)),((190,),(110,125,135,140,145,155)),
      ((180,170),(90,120,125,145,170)),((135,120,110,100),(70,90,175,200))]
results=[t for z,m in rows for t in cells(z,m)]
print('exhaustive low subset and full coupon cells',*[sum(z) for z in zip(*results)])
for j in range(3,64,2):
    y=[1+(i*i+3*i+7)%17 for i in range(j)]
    # Compute full alternating difference by coefficient aggregation.
    a=[1]
    for z in y:
        prev=a+[0]*z
        a=[x-v for x,v in zip(prev,[0]*z+a)]
    assert sum(v*max(0,sum(y)-2*n) for n,v in enumerate(a))==0
print('centre zero on 31 odd test orders through 63')