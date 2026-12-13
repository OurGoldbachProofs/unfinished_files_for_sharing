"""Lower price on previously rejected pairs; exact integer arithmetic only.
Run python3 rejected_gain.py.  No prime data.  See rejected-pairs.md.
"""
from fractions import Fraction as F
Q=10**15
def ceil(a,b):
    return (a+b-1)//b
def logs(n,d):
    # log(n/d), positive odd series with z<1/2.
    assert d<=n<=3*d and d>0
    u=n-d;v=n+d
    h=Q*u//v
    s=0
    for k in range(26):
        s+=2*h//(2*k+1)
        h=h*(u*u)//(v*v)
    # next tail <= 2 Q (1/2)^53 / (53(1-1/4)); rounding < 128.
    return s,s+128
def check(R=24000):
    assert __debug__ and R%15==0
    # W=log_X(w) endpoints in units 1/(C R).
    C=39*135
    gain=count=accepted=0
    for i in range(R//7+1,R//5):
        for j in range(max(2*R//15,(R-i)//6+1),min(i-1,(3*R//5-i-2)//3)):
            assert i+6*j>R and i+1+3*(j+1)<3*R//5 and j+1<i
            count+=1
            # x and y bracket the residual X=.6-u-v, in units of 1/R.
            # T lower bounds 1-u-2.5v, in units 1/(2R).
            y=3*R//5-i-j
            x=y-2
            T=2*R-2*(i+1)-5*(j+1)
            base=2*R*logs(x-j-1,j+1)[0]//x
            a=C*(4*R//15-j-1)
            b=max(a,min(C*(j+1),(C//39)*19*y))
            w=max(a,min(b,(C//135)*19*T))
            assert T*C>5*b and C*y>b and a>0
            # Integrals in order: 2/(T0-2.5 w), 1.9/w, -2/(y0-w), each against dw/w.
            part1=ceil(4*R*logs(w*(T*C-5*a),a*(T*C-5*w))[1],T)
            part2=ceil(19*Q*C*R*(b-w),10*w*b)
            part3=2*R*logs(b*(C*y-a),a*(C*y-b))[0]//y
            cost=part1+part2-part3
            assert cost>=0
            if base>cost:
                accepted+=1
                gain+=(base-cost)//((i+1)*(j+1))
    print("R cells kept gain numerator scale",R,count,accepted,gain,Q)
    return F(gain,Q)
if __name__=='__main__':
    assert logs(2,1)[0]>693*Q//1000
    assert logs(100,57)[1]<57*Q//100
    g=check()
    lower=F('.8767367')+g
    assert g>F('.00345841') and lower>F('.8801951')
    print("extra",float(g),"combined",float(lower))
