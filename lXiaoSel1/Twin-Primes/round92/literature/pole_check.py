"""R92f: exact rational identity and one signed P,2f' sample with an omitted pole."""
from fractions import Fraction as F
from math import factorial, isqrt
from hashlib import sha256
from pathlib import Path
from io import StringIO
from contextlib import redirect_stdout
import sys
assert __debug__

# Compact fibre arithmetic: all ordered pairs of numerator and denominator,
# including 0/0. Compare the constant-class-mod-p histogram, not complex floats.
for p in (5,7,13,19):
    for num in range(p):
        for den in range(p):
            c=[0]*p
            for z in range(1,p):
                for t in range(p):
                    c[(z*num+t*(z*den-1))%p]+=1
            if den:
                c[num*pow(den,-1,p)%p]-=p
            assert len(set(c))==1
    print("checked fibres",p,p*p)

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round87'/'lead'))
with redirect_stdout(StringIO()):
    import bias87 as a
p,m,Q,W,Z,U=a.p,a.m,a.Q,a.W,a.Z,a.U
assert (p,m)==(257,256)
E={(i,j) for i in range(1,m) for j in range(1,m)
   if (i-j)%4 and (i+j)%4 and (2*i-3*j)%4 and not (j%4==2 and i==(2*j)%m) and (i-j)%2==0}
assert len(E)==3968
assert all((k*i%m,k*j%m) in E for k in range(1,m,2) for i,j in E)

def atan(x):
    return sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(45))
pi=16*atan(5)-4*atan(239)
R=10**30
assert F(20,91*5**91)<F(1,R**2) and 4**70*R<factorial(70)
def sincos(j):
    # Bound |theta| by 4; Taylor to degree 69; round argument downward
    # by < 1/R in addition to Machin error < 1/R**2. Each trig function
    # is 1-Lipschitz. Final interval allows another unit for floor.
    j=(j+m//2)%p-m//2
    x=F(2*pi*j*R//p,R)
    assert abs(x)<4
    out=[]
    for b in [0,1]:
        t=F(1)
        for i in range(34,0,-1):
            t=1-t*x*x/((2*i+b)*(2*i+b-1))
        v=x**b*t*R//1
        out.append((v-3,v+4))
    return out
bounds=[sincos(j) for j in range(p)]
def calc(h):
    g=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
    bins=[0]*m
    for i,j in E:
        bins[(i+j)%m]+=a.Ahat[i]*a.Cbar[j]*g[(i-j)%m]%Q
    A=[0]*p
    weight=[0]*m
    for t,z in enumerate(U):
        if z==1: continue
        r=pow(z-1,-1,p)
        coef=a.lift(sum(y*W[s*t%m] for s,y in enumerate(bins)))
        assert abs(coef)<=a.ub
        A[r]+=coef
        for s in range(m): weight[s]+=Z[r]*W[s*t%m]
    assert A[0]==A[-1]==0
    assert (sum(x*y for x,y in zip(A,Z))-sum(x*y for x,y in zip(bins,weight)))%Q==0
    print("h",h,"nonzero labels mod auxiliary",sum(bool(t%Q) for t in weight),
          "SHA256",sha256(','.join(map(str,A)).encode()).hexdigest())
    for b,name in enumerate(("real","imag")):
        lo=sum(x*bnd[b][int(x<0)] for x,bnd in zip(A,bounds))
        hi=sum(x*bnd[b][int(x>=0)] for x,bnd in zip(A,bounds))
        q=R*a.den*m; s=10**10
        assert (hi-lo)*s<q
        print(name,"*10^10",lo*s//q,-(-hi*s//q))
    return A
assert calc(+2)==calc(-2)
print("PASS: finite sample; not the full signed scalar.")

