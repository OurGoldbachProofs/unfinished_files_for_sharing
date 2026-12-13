"""Rational lower bounds for the triple divisor deformation. No external packages."""
from fractions import Fraction as F

def certificate(digits, M=400_000, K=10**15):
    a = (M*digits)//10000
    assert 10000*a == M*digits and M%2==0 and 1500<=digits<=1663
    h=M//2
    def up(n,d):
        return -(-n//d)
    # Bounds valid throughout each open cell (i/M,(i+1)/M).
    lo=[0]*a + [K*M//(i+1) for i in range(a,M)]
    hi=[0]*a + [up(K*M,i) for i in range(a,M)]
    lower={1:lo}
    upper={1:hi}
    ends={}
    for k in range(2,7):
        p=q=0
        bottom=[0]*M
        top=[0]*M
        for i in range(a,M):
            bottom[i]=k*p//(i+1)
            q+=hi[i-a]
            top[i]=up(k*q,i)
            p+=lo[i-a]
        ends[k]=F(k*p,M*K),F(k*q,M*K)
        if k<=3:
            lower[k],upper[k]=bottom,top
        lo,hi=bottom,top
    def cross(t,k,j,u,v):
        return F(sum(t[k][i]*t[j][M-i-1] for i in range(u,v)),K*K*M)
    B=1-ends[3][1]/3+cross(lower,2,1,2*a,h)
    I=ends[5][1]/120
    J=cross(lower,2,3,h,M-3*a)/6
    W4=cross(upper,3,1,3*a,h)/6
    W6=ends[6][1]/72
    top=bottom=0
    # c in cell i. b=max(nu,1/2-c). d_j=1-c-j*b-(4-j)*nu.
    for i in range(M//4,M-4*a):
        bmin=max(a,h-i-1)
        bmax=max(a,h-i)
        d3max=max(0,M-i-3*bmin-a)
        d4min=max(0,M-i-1-4*bmax)
        # d^3/(36*c*b^2*nu*(b+d)) increases with d
        top+=up(K*M*d3max**3,36*i*bmin*bmin*a*(bmin+d3max))
        # d^3/(144*c*((1-c)/4)^4)
        bottom+=K*M*256*d4min**3//(144*(i+1)*(M-i)**4)
    U3=F(top,K)
    L4=F(bottom,K)
    C=B-18*I+F(9,2)*J-12*U3+24*L4-W4-W6
    # At deformation zero the best possible coefficient from exactly the
    # same fourfold envelope with pure Mobius uses the entire star cost.
    Bupper=1-ends[3][0]/3+cross(upper,2,1,2*a,h)
    Jupper=cross(upper,2,3,h,M-3*a)/6
    oldUpper=Bupper-18*ends[5][0]/120+3*Jupper-8*L4
    print(digits,*(f'{name}={value.numerator*10**12//value.denominator}' for name,value in
        [('B_low',B),('I_hi',I),('J_low',J),('W4_hi',W4),('W6_hi',W6),('U3_hi',U3),('L4_low',L4),('C_low',C),('oldUpper',oldUpper)]),
        'display=floor(1e12*bound)')
    return C,oldUpper

if __name__=='__main__':
    A,old=certificate(1511)
    assert A>F(2,10000) and old<0
    B,_=certificate(1515)
    assert B>F(44,10000)
