"""LD18: no extrapolation from finite sums."""
from fractions import Fraction as F
from math import gcd,lcm

def corner():
    P=F(14,25); S=F(12,25)
    assert P+3*S==2 and 2*P+S==F('1.6')
    assert 243*P+146*S<207
    c=(1-P)*(1-S)
    assert c==F(143,625)==(1-P**2)/3==(1-P)*(2*P-F('.6'))
    assert 304-486*P>0 and (1-P)*(243*P-61)/146<F('.227')
    assert -2*P/3==-F(28,75) and F('2.6')-4*P==F(9,25)
    print("corner",P,S,c,"third edge",(1-P)*(243*P-61)/146)

def pairs(N):
    sz=0
    for e in range(1,N+1):
        for r in range(1,N+1):
            g=gcd(e,r)
            u,v=e//g,r//g
            q=g*u*v
            for k in (-39,1,2,23,33,48,1080):
                assert gcd(k*(v-u),q)<=g*gcd(k,u)*gcd(k,v)
                for d in (1,5,7,8,22):
                    if gcd(d,q)!=1:continue
                    eq=pow(d,-1,e)*v-pow(d,-1,r)*u
                    assert (eq-(v-u)*pow(d,-1,q))%q==0
                sz+=1
    print("phase pairs",sz)

def crt(N):
    num=0
    for d in range(1,N+1):
        if d%4==0:continue
        for e in range(1,N+1):
            if e%4==0:continue
            a=d//gcd(d,2);b=e//gcd(e,2)
            for h in (-2,2):
                M=2*a*b
                sols=set(range(0,M,d)).intersection(range((-h)%e,M,e))
                if gcd(a,b)!=1:
                    assert not sols and 2%gcd(d,e)
                    continue
                inv=pow(a,-1,b)
                even=2*a*(-h//2*inv)%M
                odd=(a*(b-h*inv))%M
                assert sols==({even,odd} if (d*e)%2 else {even})
                assert len(sols)*lcm(d,e)==M
                num+=1
    print("parity CRT",num)

if __name__=="__main__":
    assert __debug__
    corner();pairs(100);crt(53)
