"""R33. Rational outward certification for the harmonic volume of a deleted shape.
Counts factor lists, not shifted primes. Run python -B practical.py.
"""
from math import factorial
from fractions import Fraction as F
assert __debug__
def ceil(x,y):
    assert y>0 and x>=0
    return (x+y-1)//y
def log_lower(z):
    return 2*(z+z**3/3+z**5/5+z**7/7)
assert sum(F(568,1000)**i/factorial(i) for i in range(7))*568>1000
assert (1+log_lower(F(1,5)))*2>5*F(555,1000)
assert 1+log_lower(F(1,3))+F(1,4)>F(7,2)*F(555,1000)
n=64
M=n*32
S=10**12
lo=[S]*(n+1)
hi=[S]*(n+1)
for i in range(n+1,M+1):
    # v=i/n, u in [j/n,(j+1)/n]. Cell length 1/n included.
    below=above=0
    for j in range((i-n+1)//2):
        if i-j<=2*(n+j):
            L=lo[j+1]//(i-j)
            U=ceil(hi[j],i-j-1)
        else:
            c=555 if 2*(i-j-1)>=5*(n+j+1) else 500
            L=(c*lo[j+1])//(1000*(n+j+1))
            U=ceil(568*hi[j],1000*(n+j))
            if i-j-1<2*(n+j+1):
                L=min(L,lo[j+1]//(i-j))
                U=max(U,ceil(hi[j],i-j-1))
        if 2*j+2<=i-n: below+=L
        above+=U
    lo.append(max(0,S-above))
    hi.append(min(hi[-1],S-below))
    assert 0<=lo[-1]<=hi[-1]<=S
Q=6000
def ranges(t0,t1):
    assert Q//2<=t0<t1<=3*Q//5
    mass=one=0
    for y in range(Q//10,4*Q//15):
        # y is the largest label; allow (y,y+1)/Q. Subtract the
        # conditional cost of a larger leftover label on y/Q<1/5.
        harm=ceil(S*max(0,(Q-y)**2-16*y*y),8*y*(Q-y))
        for t in range(t0,t1):
            dl=min(Q+y,2*Q-3*(y+1))-2*(t+1)
            if dl<=0:continue
            du=min(Q+y+1,2*Q-3*y)-2*t
            i=ceil(2*n*(t+1-y),dl)
            if i>M:continue
            j=n*(4*(t-y-1)-(Q-y))//(2*du)
            assert j>=0
            price=max(0,lo[i]-ceil(hi[min(j,M)]*harm,S))//(y+1)
            mass+=price
            if y>=Q//5: one+=price
    return F(mass,S*Q),F(one,S*Q)
total,one=ranges(Q//2,3*Q//5)
tail=F(7**41,factorial(41))*2
den=F(1,5)-F(3,5)*log_lower(F(1,11))
print('n,Q,lo f(2,5,10,20)',n,Q,[lo[k*n]/S for k in (2,5,10,20)])
print('total,one,tail,den,ratio',*[float(x) for x in [total,one,tail,den,(total-tail)/den]])
assert total-tail>F('.013799')
assert (total-tail)/den>F('.1522')
assert F('.25')+F('6.01')/8+F(6,16)+F('18.03')*F('.6')**3*F('.4')**2<2
low=F('2.8')*F('.4')*(F('.4')-F(23,19*4400))
assert (total-tail)*low/den/2>F('.034')

