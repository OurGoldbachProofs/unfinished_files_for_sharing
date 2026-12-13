"""Exact exponent and local identity checks only. See joint-incidence.md."""
from fractions import Fraction as F
from math import gcd, lcm, prod
from itertools import product
assert __debug__

def a(q):
    # 7 modulo 2, 2 modulo odd p: for tests the primitive choices are coherent
    return (2 + q//2 if q % 2 == 0 else 2) % q

def inv(x,q):
    return pow(x,-1,q)

def ev(q,n):
    return F(n % q,q)

def crt(t,p,u,q):
    assert gcd(p,q)==1
    return (t+p*((u-t)*inv(p,q) % q))%(p*q)

def exponent(s,n):
    # each line is affine in s,n, hence vertices suffice
    h=2*s-1
    r=s-n+F('.0008')
    Q=s-r
    W=h/2+F('.001')
    V=2*W
    D=n-2*h-F('.0038')
    H=Q+2*r-(1-n)
    T=1-n+H+V-D
    slack=[n-Q,s-n,F('.55')-s,F('.64')-Q-2*r,H,
        V-H-(n-Q),n-H-V-D,n-H-V-T/2,n-H-V-3*T/2+D,
        r-W,W,Q-D,D]
    assert H==h+F('.0008')
    assert min(slack)>=F('.0004'),slack
    print('s, gamma, worst slack',s,n,min(slack),'last three',*slack[6:9])

def phase_b(b, s, t, n, j, h):
    return ev(b,h*a(b)*inv(s*t*n,b))+ev(s,h*a(s)*inv(b*t*n,s))+ev(t,h*a(t)*inv(b*s*(n+b*j),t))

def test_crt():
    count=0
    for (d,r0,u1,u2,v1,v2,v3,v4),j in product(
        [(10,3,7,11,13,17,13*19,23),(55,6,7,1,13,17,19,17),
         (2,3,5,1,7,11,7,11),(15,2,1,7,1,11,13,1)],[-3,1]):
        m=r0*u1*u2*lcm(v1*v2,v3*v4)
        B=crt(0,r0*u1*lcm(v1,v3),r0*j,u2*lcm(v2,v4))
        b=d*r0
        for n in range(1,102):
            s,t,sp,tp=u1*v1,u2*v2,u1*v3,u2*v4
            defined=(gcd(n,b*s*sp)==1 and gcd(n+b*j,t*tp)==1)
            assert defined==(gcd(n,d)==1 and gcd(n+d*B,m)==1)
            if not defined:continue
            for h,k in product([-5,1,2,6],[-2,3,4,7]):
                y=(h*v3*v4-k*v1*v2)//gcd(v1*v2,v3*v4)
                left=phase_b(b,s,t,n,j,h)-phase_b(b,sp,tp,n,j,k)
                right=ev(d,a(d)*y*inv(m*n,d))+ev(m,a(m)*y*inv(d*(n+B*d),m))
                assert (left-right).denominator==1
                count+=1
    print('CRT checks',count);assert count>400

def test_sectors():
    count=0
    for w,f,m,B,w2,t,E,u,k,j in product(
        [6],[1,2,3,6],[5*7*11],[1,3],[1,5,25,35,35*11],
        [1,13],[1,17],[-3,2],[-2,0,1],[0,1,3]):
        g=gcd(m,w2);q=m//g
        a=t*E;la=t*w2*u
        n=f*(j*la+a*k)
        Bp=B*w//f
        b=(k+Bp)*inv(w2*u,q)
        assert (gcd(m,a*(n+B*w*a))==1)==(
                gcd(g,k+Bp)==1 and gcd(q,E*j+E*E*b)==1)
        if gcd(m,a*(n+B*w*a))>1:continue
        lhs=ev(m,la*inv(a*(n+B*w*a),m))
        rhs=ev(q,inv(f*g*t,q)*inv(E*j+E*E*b,q))
        assert (lhs-rhs).denominator==1
        count+=1
    print('sector checks',count);assert count>400

if __name__=='__main__':
    for s,n in product(map(F,['.52','.537']), map(F,['.452','.489'])):
        exponent(s,n)
    test_crt()
    test_sectors()