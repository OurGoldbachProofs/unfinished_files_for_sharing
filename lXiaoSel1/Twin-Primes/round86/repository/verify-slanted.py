"""Independent character-basis exact replay (Python 3 stdlib).
No import from the literature seat's code. Includes the narrow xi = conjugate chi row.
"""
from array import array
from math import isqrt
from fractions import Fraction as F
assert __debug__
X = 2**21
p = 257
m = p-1
assert (8*p)**2>X>=(4*p)**2 and 64**4<=p**3<128**4

def inputs():
    r=isqrt(2*X)
    primes=[n for n in range(2,r+1) if all(n%j for j in range(2,isqrt(n)+1))]
    spf=array('H',[0])*(2*X+1)
    u,v,w,b=(X**i for i in (161,170,206,460))
    bands={}
    for d in reversed(primes):
        spf[d*d::d]=array('H',[d])*(2*X//d-d+1)
        t=d**1000
        if u<t<=v: bands[d]=1
        if w<t<=b: bands[d]=2
        if b<t: bands[d]=3
    counts=[0]*4
    A=[0]*p; C2=[0]*p
    for n in range(X+1,2*X+1):
        k=spf[n]
        if not k:
            A[n%p]+=1; C2[n%p]-=2; counts[0]+=1
        elif k in bands and n!=k*k and not spf[n//k]:
            i=bands[k]
            C2[n%p]+=1+(i==3); counts[i]+=1
    print("counts",counts)
    assert counts==[140336,15177,146718,28523]
    return A,C2

def modulus():
    # If Q has a prime divisor u, the two tests on a force
    # 2^100 | ord_u(a) | u-1.  Since Q < 2^200, Q is prime.
    for k in range(1,1000):
        Q=1+2**100*p*k
        for a in (3,5,7):
            if pow(a,(Q-1)//2,Q)!=Q-1: continue
            assert pow(a,Q-1,Q)==1 and Q<2**200
            om=pow(a,(Q-1)//m,Q)
            z=next(pow(b,(Q-1)//p,Q) for b in range(2,1000) if pow(b,(Q-1)//p,Q)!=1)
            assert pow(om,128,Q)==Q-1 and pow(z,p,Q)==1
            print('Q,certificate,omega,zeta',Q,a,om,z)
            return Q,om,z
    raise ArithmeticError

A,C2=inputs()
Q,om,z=modulus()
g=3
assert pow(g,128,p)==p-1
U=[pow(g,l,p) for l in range(m)]
Z=[pow(z,j,Q) for j in range(p)]
W=[pow(om,i,Q) for i in range(m)]
def fourier(v,sign):
    Fv=[sum(c*Z[(sign*x*y)%p] for x,c in enumerate(v))%Q for y in U]
    return [sum(t*W[(-sign*i*l)%m] for l,t in enumerate(Fv))%Q for i in range(m)]
P=fourier(A,1); B=fourier(C2,-1)
# Raw numerator bound for the unnormalised sum. The allowed index sets
# are invariant under simultaneous multiplication by units modulo m.
bound=m**5 * sum(map(abs,A)) * sum(map(abs,C2))
assert 2*bound<Q
expected={(1,-1,64):[F(-275761,16)]*2,
          (2,-2,32):[F(-275761,16)]*2,
          (2,3,64):[F(-1194419065,1024),F(1040304903,1024)],
          (1,1,64):[F(0),F(0)]}
for pos,h in enumerate([2,-2]):
    G=[sum(Z[(-h*y)%p]*W[(l*d)%m] for l,y in enumerate(U))%Q for d in range(m)]
    # i,j=0 (principal) not included. Non-unit inputs contribute there only.
    core={(i,j):P[i]*B[j]*G[(i-j)%m]%Q for i in range(1,m)
          for j in range(1,m) if ((i-j)*64)%m}
    for a,b,d in [*expected,(1,-1,1)]:
        vals=[t for (i,j),t in core.items() if not (d*(a*i-b*j))%m]
        n=sum(vals)%Q
        if 2*n>Q: n-=Q
        assert abs(n)<=bound
        v=F(n,2*m*m)
        if d==1:
            assert len(vals)==128 and v!=0
        else:assert v==expected[a,b,d][pos]
        print('a b d h pairs row',a,b,d,h,len(vals),v)
print("PASS finite beta=0 only; neither the asymptotic cutoff nor an integrated bound.")
