"""K5 envelope with and without the triple deformation. Adapted from ../round2/triple-certificate.py. No external packages."""
from fractions import Fraction as F

def certificate(digits, M=400_000, K=10**15):
    a = (M*digits)//10000
    assert 10000*a == M*digits and M%2==0 and 1480<=digits<=1663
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
    top=bottom=cost4=0
    # c in cell i. b=max(nu,1/2-c). d_j=1-c-j*b-(4-j)*nu.
    for i in range(M//4,M-4*a):
        bmin=max(a,h-i-1)
        bmax=max(a,h-i)
        d3max=max(0,M-i-3*bmin-a)
        d4min=max(0,M-i-1-4*bmax)
        d4max=max(0,M-i-4*bmin)
        cost4+=up(K*M*d4max**3,144*i*bmin**3*(bmin+d4max))
        # d^3/(36*c*b^2*nu*(b+d)) increases with d
        top+=up(K*M*d3max**3,36*i*bmin*bmin*a*(bmin+d3max))
        # d^3/(144*c*((1-c)/4)^4)
        bottom+=K*M*256*d4min**3//(144*(i+1)*(M-i)**4)
    U3=F(top,K)
    L4=F(bottom,K)
    U4=F(cost4,K)
    # Jensen at each triple sum t. The ratio u=(t-2*c)/(1-t)
    # with c=nu+11/18*(t-3nu) equals (15nu-2t)/(9*(1-t)).
    # Compute lower bounds via the atanh series on each cell.
    vol1=0
    for i in range(3*a,h):
        num=15*a-2*(i+1)
        den=9*(M-i)
        assert 0<num<den
        tlo=K*num//den
        power=tlo
        lg=0
        for j in range(1,12,2):
            lg+=2*power//j
            power=power*tlo*tlo//(K*K)
        vol1+=27*M*(i-3*a)**2*lg//(12*(i+1)**3*(M-i))
    L1=F(vol1,K)
    k=F(3443,1000)
    pure=B+(k-1)*(-6*I+J)-2*k*U4
    triple=B+(k-1)*(-6*I+F(3,2)*J)-3*k*U3+6*k*L4-W4-W6
    quint=triple+3*(k*L1-J/2-W4-W6)
    print(digits,*(f'{name}={value.numerator*10**12//value.denominator}' for name,value in
        [('B_low',B),('I_high',I),('J_low',J),('W4_high',W4),('W6_high',W6),('U3_high',U3),('L4_low',L4),('U4_high',U4),('pure_low',pure),('triple_low',triple),('L1_low',L1),('quint_low',quint)]),
        'display=floor(1e12*bound)')
    return pure,triple,quint

def envelope_check():
    H=sum(F(1,i) for i in range(1,1001))
    lower_log1000=6*sum(F(9,11)**j/j for j in range(1,204,2))
    assert H-lower_log1000<F(578,1000)
    from math import factorial
    upper_exp=sum(F(578,1000)**j/factorial(j) for j in range(14))+F(2,factorial(14))
    assert upper_exp<F(1783,1000)
    upper_K0=4-F(1000,1783)+F(3,50)**2
    assert upper_K0<F(3443,1000)

if __name__=='__main__':
    envelope_check()
    P,T,Q=certificate(1498)
    assert Q>F(33,10**6)
    P,T,Q=certificate(1499)
    assert P>F(344,10**6) and T>F(944,10**6) and Q>F(1056,10**6)
    P,T,Q=certificate(1500)
    assert P>F(1354,10**6) and T>F(1947,10**6) and Q>F(2077,10**6)

