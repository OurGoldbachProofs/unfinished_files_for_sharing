"""Finite arithmetic checks for LD51. No premise on prime correlations."""
from itertools import permutations
from collections import Counter
from fractions import Fraction as Q
from math import comb,factorial
from coupon47 import group
D0=10**6
d=Q(4,D0**2)
loss=29*Q(533,1000)**28+29*28*d
refund=comb(16,8)*Q('0.2304')**8*(1-16*(1-Q(233,640))**7-16*7*d/Q('.36'))/2**15
assert Q('.64')**29>loss and refund>loss and 2*29**2*d<2**-15
s=1-200*Q('.55')**199-200*199*d
assert s>0 and 58/(1-loss)/(200*s)<Q('.31')
assert 1-Q(3,D0**2)-Q('.533')>Q('.45')
print("D=1e6; loss, refund, cD upper:",float(loss),float(refund),float(58/(1-loss)/(200*s)))
def cheb(D):
    N=D*D
    def T(k):
        x=N-2*k
        a,b=1,x
        for i in range(2,D+1):
            a,b=b,2*x*b-N*N*a
        return b
    # polynomial values scaled by N^D
    row=[T(k) for k in range(D+1)]
    a0,a1=row[:2]
    new=[]
    for i in range(D+1):
        new.append(row[0])
        row=[v-u for u,v in zip(row,row[1:])]
    m=sum(Q(v,factorial(i)) for i,v in enumerate(new))
    assert -27*a0<100*m<0 and a0==N**D
    assert Q(-1,2)<(a1-m)/(a0-m)<0
    new[0]-=m
    assert sum(Q(v,factorial(i)) for i,v in enumerate(new))==0
    assert all(abs(v)<=(a0-m)*2**i for i,v in enumerate(new))
    for k in {0,1,2,7,N//3,N//2,N-1,N}:
        assert sum(comb(k,i)*v for i,v in enumerate(new))==T(k)-m
        assert abs(T(k)-m)<=a0-m
    return len(new)
print("Chebyshev Poisson, Newton:",sum(map(cheb,[8,10,14,20,28,50,80,120])))
def singleton(chunks,mark):
    assert mark+sum(chunks)==1000 and 1000*max(chunks)<450*sum(chunks)
    H=Counter(group(chunks,p) for p in permutations(range(len(chunks))))
    coeff=Counter()
    for sets,num in H.items():
        full=(mark,)+sets
        for mask in range(1<<len(full)):
            selected=tuple(t for i,t in enumerate(full) if mask>>i&1)
            if sum(selected)<=533:
                coeff[mask&1,selected]+=(-1)**len(full)*num
    assert not any(coeff.values())
    return tuple(sum(i==par for i,rows in coeff) for par in (0,1))
a=[singleton(y,10) for y in [(100,169,235,244,242),(68,93,111,186,201,331),(51,77,112,159,169,195,227)]]
print("all chosen-sublist coefficients, omitted/chosen marker:",a)
# In (6) the fixed global implicit constants are NOT used for a finite threshold.
# Compare only the kernel scales at epsilon=exp(-24), r=40.
assert sum(Q('0.69315')**i/factorial(i) for i in range(10))>2
assert Q(2,6)*(24-3)**2>58/(1-loss)
assert 3**24*6**80*10**15<factorial(80)
print("three-layer deficit exceeds:",float(Q(2,6)*(24-3)**2-58/(1-loss)))
