"""R34. Directed ordinary k-prime masses and finite signed prices."""
from math import factorial as fac, comb
from fractions import Fraction as F
assert __debug__
def conv(P,Q):
    R=[0]*(len(P)+len(Q)-1)
    for i,x in enumerate(P):
        for j,y in enumerate(Q):
            R[i+j]+=x*y
    return R
def mass(k,N=88):
    c=6-k
    B=(c+2)**(N+1)
    P=[0]*(N+1)
    for l in range(N+1):
        b=2*c**l*(c+2)**(N-l)
        for i in range(l+1):
            P[i]+=b*comb(l,i)*(-2)**i
    P=[p*fac(i) for i,p in enumerate(P)]
    prod=[1]
    for _ in range(k):
        prod=conv(prod,P)
    v=sum(F(p,fac(i+k-1)) for i,p in enumerate(prod))
    v*=F(6*c**(k-1),fac(k))
    return v/(B+c**(N+1))**k, v/(B-c**(N+1))**k
m=[mass(k) for k in (2,3,4,5)]
l,h=(sum(t) for t in zip(*m))
print('m2...m5',[(float(a),float(b)) for a,b in m])
print('c,6cm5', float(l),float(h),float(6*h*m[-1][1]))
assert F('.000874477749586')<m[3][0]<=m[3][1]<F('.000874477749587')
assert F('2.36875810881013')<l<=h<F('2.36875810881014')
assert 6*h*m[3][1]<F('.012428557562')
def ceil(x,y):return (x+y-1)//y
S=10**15
def loghi(p,q):
    assert q<=p<=3*q
    z=ceil(S*(p-q),p+q)
    z2=ceil(z*z,S)
    val=0
    for i in range(1,28,2):
        val+=ceil(2*z,i)
        z=ceil(z*z2,S)
    return val+ceil(8*z,3*29)
Q=20_000
P4=0
for j in range(2*Q,5*Q//2):
    x=loghi(j+1-Q,Q)
    y=loghi((5*Q-j)*(6*Q-2*j),j*Q)
    P4+=ceil(12*Q*x*y,S*j*(6*Q-j))
extra=F(P4,S)
print('no-two-large: m4 extra, total charge',float(extra),float((6*m[3][1]+extra)*h))
assert extra<F('.064654')
assert (6*m[3][1]+extra)*h<F('.165578')
for L,margins in [('3.105561',('.317014','.304585','.151436')),
                   ('3.115856',('.327309','.314880','.161731'))]:
    bare=l*l-h*F('3.545977')+F(L)
    for debit,goal in zip((0,6*m[-1][1],6*m[-1][1]+extra),margins):
        assert bare-h*debit>F(goal)

